#!/usr/bin/env python3
"""
listar_contas.py — mostra account_id e location_id que o token de um cliente enxerga.

    python3 listar_contas.py <slug>

Use depois de autenticar, para preencher o schedule.json. Se a loja esperada nao
aparecer, o login foi feito com a conta Google errada.
"""
import glob, json, os, pickle, sys
import urllib.error, urllib.parse, urllib.request

CLIENT_ID = "997590535932-41vlcbi2qq45hhfqh6mprktmlhicl2as.apps.googleusercontent.com"
AUTH_DIR = os.path.expanduser("~/Documents/AXEL identidade visual/JSON API GMB/gbp-auth")


def client_secret():
    for p in glob.glob(os.path.join(AUTH_DIR, "*", "client_secret_*.json")):
        d = json.load(open(p)); k = list(d)[0]
        if d[k]["client_id"] == CLIENT_ID:
            return d[k]["client_secret"]
    sys.exit(f"ERRO: client_secret do client {CLIENT_ID[:30]}... nao encontrado")


def get(url, token):
    req = urllib.request.Request(url)
    req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def main():
    if len(sys.argv) < 2:
        sys.exit("uso: python3 listar_contas.py <slug>")
    slug = sys.argv[1]

    tp = os.path.join(AUTH_DIR, slug, "token.json")
    if not os.path.exists(tp):
        sys.exit(f"ERRO: {tp} nao existe. Rode autenticar.py {slug} antes.")

    rt = pickle.load(open(tp, "rb")).refresh_token
    data = urllib.parse.urlencode({
        "grant_type": "refresh_token", "refresh_token": rt,
        "client_id": CLIENT_ID, "client_secret": client_secret()}).encode()
    try:
        at = json.loads(urllib.request.urlopen(urllib.request.Request(
            "https://oauth2.googleapis.com/token", data=data, method="POST"),
            timeout=30).read())["access_token"]
    except urllib.error.HTTPError as e:
        err = json.loads(e.read()).get("error", "?")
        dicas = {
            "invalid_grant": "token expirado/revogado -> refazer autenticar.py",
            "unauthorized_client": "token emitido por OUTRO client -> refazer com o 41vlcbi2",
            "invalid_client": "client_secret errado",
        }
        sys.exit(f"ERRO {err}: {dicas.get(err, '')}")

    contas = get("https://mybusinessaccountmanagement.googleapis.com/v1/accounts",
                 at).get("accounts", [])
    if not contas:
        sys.exit("Nenhuma conta visivel. Login provavelmente feito com o Gmail errado.")

    for c in contas:
        print(f"\naccount_id: {c['name']}   ({c.get('accountName', '')})")
        try:
            locs = get(
                f"https://mybusinessbusinessinformation.googleapis.com/v1/{c['name']}"
                f"/locations?readMask=name,title,storefrontAddress&pageSize=100",
                at).get("locations", [])
        except urllib.error.HTTPError as e:
            print(f"   (erro ao listar lojas: {e.code})")
            continue
        for l in locs:
            a = l.get("storefrontAddress", {})
            cidade = ", ".join(x for x in [a.get("locality"), a.get("administrativeArea")] if x)
            print(f"   location_id: {l['name']}")
            print(f"                {l.get('title')} — {cidade}")

    print("\nCopie esses IDs para o schedule.json (account_id + location_id).")
    print("Loja com texto proprio = slug proprio. Mesmo texto nas duas = location_ids (lista).")


if __name__ == "__main__":
    main()
