#!/usr/bin/env python3
"""Publica FOTOS (galeria da ficha do Google) agendadas, uma pasta por cliente.

Le <cliente>/fotos-<AAAA-MM>/fotos.json:
  {"mes": "2026-12", "fotos": [{"date": "2026-12-08", "file": "FOTO01.jpg", "category": "INTERIOR"}, ...]}
e publica as fotos cuja data ja chegou (hora de Nova York) e que ainda nao estao na ficha.
Cada foto vai com a descricao-marcador "<cliente> <mes> <arquivo>", usada pra nao repetir.
Se o robo atrasar ou falhar um dia, no dia seguinte ele publica as que ficaram (no maximo
MAX_POR_DIA por execucao, pra nao despejar tudo de uma vez).

Usa a mesma conta, location_id e secrets do post_gbp_action.py (schedule.json do mes).
Env: GBP_REFRESH_TOKEN, GBP_CLIENT_ID, GBP_CLIENT_SECRET, GBP_CLIENTE, DATE_OVERRIDE (opcional),
     DRY_RUN=1 (so lista o que faria, sem publicar).
"""
import datetime, json, os, sys, urllib.error, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

MAX_POR_DIA = 2
CLIENTE = os.environ['GBP_CLIENTE']
DRY = os.environ.get('DRY_RUN') == '1'
hoje = os.environ.get('DATE_OVERRIDE') or datetime.datetime.now(ZoneInfo('America/New_York')).strftime('%Y-%m-%d')
mes = hoje[:7]

pasta = f'{CLIENTE}/fotos-{mes}'
if not os.path.exists(f'{pasta}/fotos.json'):
    print(f'Sem fotos agendadas em {pasta}. Nada a fazer.')
    sys.exit(0)
fotos = json.load(open(f'{pasta}/fotos.json'))['fotos']

sched = json.load(open(f'{CLIENTE}/{mes}/schedule.json'))
account, location = sched['account_id'], sched['location_id']
gh_user, repo = sched.get('github_username', 'axelseo'), sched.get('repo', 'axel-gbp-media')


def token():
    data = urllib.parse.urlencode({'grant_type': 'refresh_token', 'refresh_token': os.environ['GBP_REFRESH_TOKEN'],
                                   'client_id': os.environ['GBP_CLIENT_ID'], 'client_secret': os.environ['GBP_CLIENT_SECRET']}).encode()
    with urllib.request.urlopen(urllib.request.Request('https://oauth2.googleapis.com/token', data=data), timeout=30) as r:
        return json.loads(r.read())['access_token']


def api(tk, url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method='POST' if body else 'GET')
    req.add_header('Authorization', 'Bearer ' + tk)
    req.add_header('Content-Type', 'application/json')
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        print(f'ERRO HTTP {e.code}: {e.read().decode("utf-8", "ignore")[:600]}')
        raise


tk = token()
base = f'https://mybusiness.googleapis.com/v4/{account}/{location}/media'
ja = set()
pt = ''
while True:
    r = api(tk, base + '?pageSize=100' + (f'&pageToken={pt}' if pt else ''))
    for m in r.get('mediaItems', []):
        ja.add((m.get('description') or '').strip())
    pt = r.get('nextPageToken')
    if not pt:
        break
print(f'{CLIENTE}: {len(ja)} midias na ficha; hoje = {hoje}')

pendentes = [f for f in fotos if f['date'] <= hoje and f'{CLIENTE} {mes} {f["file"]}' not in ja]
print(f'Pendentes ate hoje: {len(pendentes)} (publica no maximo {MAX_POR_DIA})')
falhou = False
for f in pendentes[:MAX_POR_DIA]:
    marcador = f'{CLIENTE} {mes} {f["file"]}'
    url = f'https://raw.githubusercontent.com/{gh_user}/{repo}/main/{pasta}/{f["file"]}'
    print(f'-> {f["date"]} {f["file"]} ({f["category"]}) {url}')
    if DRY:
        continue
    try:
        res = api(tk, base, {'mediaFormat': 'PHOTO', 'locationAssociation': {'category': f['category']},
                             'sourceUrl': url, 'description': marcador})
        print('   OK', res.get('name'), res.get('googleUrl', '')[:80])
    except Exception:
        falhou = True
sys.exit(1 if falhou else 0)
