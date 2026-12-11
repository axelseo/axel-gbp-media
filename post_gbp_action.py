#!/usr/bin/env python3
"""
post_gbp_action.py — Executado diariamente pelo GitHub Actions
Axel SEO Digital Solutions

Posta o card do dia no Google Business Profile via API direta.
Credenciais vem de GitHub Secrets (variaveis de ambiente).

Coloque este arquivo na RAIZ do repositorio axel-gbp-media.
"""
import os
import sys
import json
import datetime
import time
import urllib.request
import urllib.parse
import urllib.error

# ── Variaveis de ambiente (GitHub Secrets) ────────────────────────────────────
REFRESH_TOKEN = os.environ.get('GBP_REFRESH_TOKEN', '')
CLIENT_ID     = os.environ.get('GBP_CLIENT_ID', '')
CLIENT_SECRET = os.environ.get('GBP_CLIENT_SECRET', '')
CLIENTE       = os.environ.get('GBP_CLIENTE', 'kadosh')
DATE_OVERRIDE = os.environ.get('DATE_OVERRIDE', '').strip()

# ── Validacao ─────────────────────────────────────────────────────────────────
missing = [k for k, v in {
    'GBP_REFRESH_TOKEN': REFRESH_TOKEN,
    'GBP_CLIENT_ID':     CLIENT_ID,
    'GBP_CLIENT_SECRET': CLIENT_SECRET,
    'GBP_CLIENTE':       CLIENTE,
}.items() if not v]

if missing:
    print(f"ERRO: Secrets faltando: {missing}")
    print("Configure em: Settings > Secrets and variables > Actions")
    sys.exit(1)

# ── Fotos agendadas da galeria (só Neptune; não interfere no post) ─────────────
# Pedido da Rachel em 07/12/2026: 15 fotos por ficha no mês. O post_gbp_media.py
# publica as fotos de <cliente>/fotos-<mes>/fotos.json cuja data chegou.
if CLIENTE.startswith('neptune-') and os.path.exists('post_gbp_media.py') and not os.environ.get('CATCHUP_FILHO'):
    import subprocess
    try:
        subprocess.run([sys.executable, 'post_gbp_media.py'], timeout=300)
    except Exception as e:
        print(f"AVISO: fotos agendadas falharam ({e}); seguindo com o post.")

# ── Recuperacao de dias perdidos (11/12/2026) ────────────────────────────────
# O cron do GitHub atrasa muitas horas. Em 10/12 o run da Adriana so rodou depois da
# meia-noite de Nova York, achou que "hoje" era 11/12 e o card do dia 10 nunca saiu,
# sem nenhum erro. Agora, sem DATE_OVERRIDE, o robo olha os ultimos 3 dias (data de Nova
# York) e roda cada um em ordem; o que ja esta na ficha e pulado pelo ja_postado().
if not DATE_OVERRIDE and not os.environ.get('CATCHUP_FILHO'):
    import subprocess
    from zoneinfo import ZoneInfo
    hoje_ny = datetime.datetime.now(ZoneInfo('America/New_York')).date()
    falhou = 0
    for atras in (3, 2, 1, 0):
        dia = (hoje_ny - datetime.timedelta(days=atras)).isoformat()
        print(f"\n===== Dia {dia} ({'hoje' if atras == 0 else f'recuperando, {atras} dia(s) atras'}) =====", flush=True)
        env = dict(os.environ, DATE_OVERRIDE=dia, CATCHUP_FILHO='1')
        rc = subprocess.run([sys.executable, os.path.abspath(__file__)], env=env).returncode
        falhou = falhou or rc
    sys.exit(falhou)

# ── Data de hoje ──────────────────────────────────────────────────────────────
if DATE_OVERRIDE:
    today = DATE_OVERRIDE
    print(f"[{'RECUPERACAO' if os.environ.get('CATCHUP_FILHO') else 'MODO TESTE'}] Postando como se fosse: {today}")
else:
    # Data de Nova York, nao UTC: o GitHub atrasa o agendamento (ja rodou 14 h depois)
    # e, em UTC, a execucao caia no dia seguinte e pulava o post (We Dental, 07/12/2026).
    from zoneinfo import ZoneInfo
    today = datetime.datetime.now(ZoneInfo('America/New_York')).date().isoformat()

print(f"Data de postagem: {today}")
mes = today[:7]  # YYYY-MM

# ── Carregar schedule.json ─────────────────────────────────────────────────────
schedule_path = f"{CLIENTE}/{mes}/schedule.json"
print(f"Carregando schedule: {schedule_path}")

if not os.path.exists(schedule_path):
    # Sai com 0 de proposito: falta de conteudo do mes nao e erro tecnico.
    # Com exit(1) o GitHub mandava e-mail de falha TODO DIA ate o conteudo subir,
    # que era justamente o ruido que fazia ninguem mais olhar os e-mails.
    # O ::warning:: deixa o run verde mas sinalizado na aba Actions.
    print(f"::warning::Sem conteudo para {CLIENTE} em {mes}: {schedule_path} nao existe")
    print(f"AVISO: schedule.json nao encontrado: {schedule_path}")
    print("Suba o conteudo do mes antes do dia 1. Nenhum post foi feito hoje.")
    sys.exit(0)

with open(schedule_path, encoding='utf-8') as f:
    schedule = json.load(f)

# ── Encontrar post de hoje ────────────────────────────────────────────────────
post = next((p for p in schedule.get('posts', []) if p['date'] == today), None)

if not post:
    print(f"Nenhum post agendado para {today}.")
    print("Schedule cobre: {} a {}".format(
        schedule.get('data_inicio', '?'),
        schedule.get('data_fim', '?')
    ))
    sys.exit(0)

print(f"Card #{post['card']}: {post['filename']}")
print(f"Descricao: {post['description'][:80]}...")

# ── URL da imagem (publica no GitHub) ─────────────────────────────────────────
github_username = schedule.get('github_username', 'axelseo')
repo            = schedule.get('repo', 'axel-gbp-media')
image_url = (
    f"https://raw.githubusercontent.com/{github_username}/{repo}/main"
    f"/{CLIENTE}/{mes}/{post['filename']}"
)
# Post com video (opcional): "media_format": "VIDEO" e "media_path" relativo a pasta do cliente
media_format = post.get('media_format', 'PHOTO')
if post.get('media_path'):
    if post['media_path'].startswith('http'):
        # URL publica pronta (ex.: axelseo.github.io/axel-midia/v/K6.mp4), sem duplicar o video no repo
        image_url = post['media_path']
    else:
        image_url = f"https://raw.githubusercontent.com/{github_username}/{repo}/main/{CLIENTE}/{post['media_path']}"
print(f"Imagem URL: {image_url}")

# ── Obter access token via refresh token ─────────────────────────────────────
def get_access_token():
    data = urllib.parse.urlencode({
        'grant_type':    'refresh_token',
        'refresh_token': REFRESH_TOKEN,
        'client_id':     CLIENT_ID,
        'client_secret': CLIENT_SECRET,
    }).encode()
    req = urllib.request.Request(
        'https://oauth2.googleapis.com/token',
        data=data,
        method='POST'
    )
    req.add_header('Content-Type', 'application/x-www-form-urlencoded')
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', errors='ignore')
        print(f"ERRO HTTP ao obter token: {e.code} — {body}")
        if 'invalid_grant' in body:
            print("Token expirado ou revogado.")
            print("Solucao: Reautentique localmente e atualize o Secret GBP_REFRESH_TOKEN.")
        sys.exit(1)
    token = result.get('access_token')
    if not token:
        print(f"ERRO: access_token nao retornado: {result}")
        sys.exit(1)
    return token

# ── Postar no GBP ─────────────────────────────────────────────────────────────
def _data_gbp(iso):
    y, m, d = (int(x) for x in iso.split('-'))
    return {'year': y, 'month': m, 'day': d}


def post_to_gbp(token, account_id, location_id, summary, image_url, language='en-US', cta=None, media_format='PHOTO', offer=None):
    url = f'https://mybusiness.googleapis.com/v4/{account_id}/{location_id}/localPosts'
    body_dict = {
        'languageCode': language,
        'summary': summary,
        'topicType': 'STANDARD',
        'callToAction': cta if cta else {'actionType': 'CALL'},
        'media': [{'mediaFormat': media_format, 'sourceUrl': image_url}],
    }
    # Post de OFERTA (opcional, so quando o post do schedule traz "offer").
    # O Google ignora o callToAction em oferta: o botao "Ver oferta" leva ao
    # redeem_url. Formato no schedule.json:
    #   "offer": {"title": "...", "start": "YYYY-MM-DD", "end": "YYYY-MM-DD",
    #             "coupon": "CODIGO", "redeem_url": "https://...", "terms": "..."}
    if offer:
        body_dict['topicType'] = 'OFFER'
        body_dict.pop('callToAction', None)
        body_dict['event'] = {
            'title': offer['title'],
            'schedule': {'startDate': _data_gbp(offer['start']), 'endDate': _data_gbp(offer['end'])},
        }
        oferta = {}
        if offer.get('coupon'):
            oferta['couponCode'] = offer['coupon']
        if offer.get('redeem_url'):
            oferta['redeemOnlineUrl'] = offer['redeem_url']
        if offer.get('terms'):
            oferta['termsConditions'] = offer['terms']
        if oferta:
            body_dict['offer'] = oferta
    body = json.dumps(body_dict).encode('utf-8')
    req = urllib.request.Request(url, data=body, method='POST')
    req.add_header('Authorization', f'Bearer {token}')
    req.add_header('Content-Type', 'application/json; charset=utf-8')
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', errors='ignore')
        print(f"ERRO HTTP ao postar: {e.code} — {body}")
        if e.code == 401:
            print("Token invalido. Verifique o Secret GBP_REFRESH_TOKEN.")
        elif e.code == 403:
            print("Permissao negada. Verifique account_id e location_id.")
        sys.exit(1)

# ── Verificar que o post tem imagem ──────────────────────────────────────────
def verify_has_image(token, post_name, retries=3):
    url = f'https://mybusiness.googleapis.com/v4/{post_name}'
    for attempt in range(retries):
        req = urllib.request.Request(url)
        req.add_header('Authorization', f'Bearer {token}')
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read())
            media = data.get('media', [])
            if media and (media[0].get('sourceUrl') or media[0].get('googleUrl')):
                return True
            elif media:
                return False  # media existe mas sem URL
        except Exception as e:
            print(f"   Tentativa {attempt+1} falhou: {e}")
        if attempt < retries - 1:
            print(f"   Aguardando 15s antes da proxima tentativa...")
            time.sleep(15)
    return None  # inconclusivo

# ── Execucao principal ────────────────────────────────────────────────────────
print("\nObtendo token OAuth...")
token = get_access_token()
print("Token obtido.")

account_id   = schedule.get('account_id', '')
location_id  = schedule.get('location_id', '')
location_ids = schedule.get('location_ids', [])
language     = schedule.get('language', 'en-US')
cta_default  = schedule.get('cta')  # ex: {'actionType': 'BOOK', 'url': 'https://...'}

# Suporte a 1 localizacao (location_id) OU varias (location_ids)
if location_ids:
    targets = location_ids
elif location_id:
    targets = [location_id]
else:
    print("ERRO: nenhum location_id ou location_ids encontrado no schedule.json")
    sys.exit(1)

print(f"\nPostando em {len(targets)} localizacao(oes)...")
print(f"  Account: {account_id}")

def ja_postado(token, account_id, lid, summary):
    # 27/11/2026: o cron do GitHub atrasou e rodou depois da meia-noite, postando o card
    # do dia seguinte duas vezes (C5 em 24/11). Se o mesmo texto ja esta entre os ultimos
    # posts da ficha, nao posta de novo.
    url = f'https://mybusiness.googleapis.com/v4/{account_id}/{lid}/localPosts?pageSize=10'
    req = urllib.request.Request(url)
    req.add_header('Authorization', f'Bearer {token}')
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read())
    except Exception as e:
        print(f"  (nao consegui conferir posts anteriores: {e})")
        return False
    return any((p.get('summary') or '').strip() == summary.strip() for p in data.get('localPosts', []))

resultados = []
for i, lid in enumerate(targets, 1):
    print(f"\n[{i}/{len(targets)}] Location: {lid}")
    if ja_postado(token, account_id, lid, post['description']):
        print("  Ja existe post com este texto na ficha: nao posta de novo.")
        resultados.append({'location': lid, 'post_name': '(ja postado)', 'state': 'PULADO'})
        continue
    cta = post.get('cta') or cta_default
    if cta:
        print(f"  CTA: {cta.get('actionType')} -> {cta.get('url','(sem url)')}")
    result = post_to_gbp(token, account_id, lid, post['description'], image_url, language, cta, media_format, post.get('offer'))
    post_name = result.get('name', '')
    state     = result.get('state', '')
    print(f"  Post criado: {post_name}")
    print(f"  Estado: {state}")

    # Verificacao da imagem (nao-fatal: GBP processa async)
    print(f"  Verificando imagem (aguardando 15s para GBP processar)...")
    time.sleep(15)
    has_image = verify_has_image(token, post_name)
    if has_image is True:
        print(f"  VERIFICACAO OK: post tem imagem!")
    else:
        print(f"  AVISO: imagem ainda sendo processada pelo GBP (comportamento normal).")

    resultados.append({'location': lid, 'post_name': post_name, 'state': state})

    if i < len(targets):
        print("  Aguardando 5s antes da proxima localizacao...")
        time.sleep(5)

print(f"""
==============================
Card #{post['card']} postado com sucesso!
  Data:        {today}
  Cliente:     {schedule.get('nome', CLIENTE)}
  Localizacoes:{len(targets)}
""")
for r in resultados:
    print(f"  {r['location']} -> {r['post_name']} [{r['state']}]")
print(f"""
  Imagem: {image_url}
==============================
""")

