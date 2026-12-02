#!/usr/bin/env python3
"""
checkup.py — diagnostico da automacao GBP de um cliente.

    python3 checkup.py <slug> [YYYY-MM] [--auth <pasta-gbp-auth>]

Verifica de fora, sem tocar em nada: workflow, cron, schedule, imagens, CTA,
token OAuth e conteudo do mes seguinte.

Sai 0 se nao houver falha, 1 se houver. Avisos nao derrubam.
"""
import argparse, base64, datetime, json, os, pickle, subprocess, sys
import urllib.error, urllib.parse, urllib.request

REPO = "axelseo/axel-gbp-media"
RAW = f"https://raw.githubusercontent.com/{REPO}/main"
AUTH_DIR_PADRAO = os.path.expanduser(
    "~/Documents/AXEL identidade visual/JSON API GMB/gbp-auth")
CLIENT_ID = "997590535932-41vlcbi2qq45hhfqh6mprktmlhicl2as.apps.googleusercontent.com"

ok, avisos, falhas = [], [], []
def OK(m):   ok.append(m);     print(f"  [OK]    {m}")
def AV(m):   avisos.append(m); print(f"  [AVISO] {m}")
def FA(m):   falhas.append(m); print(f"  [FALHA] {m}")


def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, cwd="/tmp")
    return r.stdout.strip()


def http(url, method="HEAD"):
    try:
        with urllib.request.urlopen(
                urllib.request.Request(url, method=method,
                                       headers={"User-Agent": "Mozilla/5.0"}),
                timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def client_secret_local(auth_dir):
    import glob
    for p in glob.glob(os.path.join(auth_dir, "*", "client_secret_*.json")):
        d = json.load(open(p))
        k = list(d)[0]
        if d[k]["client_id"] == CLIENT_ID:
            return d[k]["client_secret"]
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("mes", nargs="?", default=datetime.date.today().strftime("%Y-%m"))
    ap.add_argument("--auth", default=AUTH_DIR_PADRAO)
    ap.add_argument("--auth-slug", default=None,
                    help="pasta em gbp-auth se diferente do slug (ex: adriana p/ adriana-salem)")
    a = ap.parse_args()

    slug, mes = a.slug, a.mes
    hoje = datetime.date.today()
    print(f"\n=== CHECK-UP: {slug} / {mes} ===\n")

    # 1. schedule -------------------------------------------------------------
    print("1. SCHEDULE")
    try:
        sch = json.loads(urllib.request.urlopen(
            f"{RAW}/{slug}/{mes}/schedule.json", timeout=20).read().decode())
    except Exception as e:
        FA(f"nao consegui ler {slug}/{mes}/schedule.json ({e})")
        print(f"\n=== RESUMO: {len(ok)} ok | {len(avisos)} avisos | {len(falhas)} falhas ===")
        return 1

    posts = sch.get("posts", [])
    OK(f"{len(posts)} posts | {sch.get('nome', slug)}")
    datas = [p["date"] for p in posts]
    dup = {d for d in datas if datas.count(d) > 1}
    (FA if dup else OK)(f"datas duplicadas: {sorted(dup)}" if dup else "sem datas duplicadas")

    futuros = [p for p in posts if datetime.date.fromisoformat(p["date"]) > hoje]
    if futuros:
        OK(f"{len(futuros)} posts futuros ({futuros[0]['date']} -> {futuros[-1]['date']})")
    else:
        AV("nenhum post futuro — mes encerrado ou datas ja passaram")

    longos = [p["card"] for p in posts if len(p.get("description", "")) > 1500]
    (FA if longos else OK)(f"descricoes acima de 1500 chars: {longos}" if longos
                           else "todas as descricoes dentro de 1500 chars")

    # 2. imagens --------------------------------------------------------------
    print("\n2. IMAGENS DOS POSTS FUTUROS")
    alvo = futuros or posts[-3:]
    ruins = []
    for p in alvo:
        fn = p["filename"]
        if " " in fn or any(ord(c) > 127 for c in fn):
            ruins.append((p["card"], "espaco ou acento no nome"))
            continue
        s = http(f"{RAW}/{slug}/{mes}/{fn}")
        if s != 200:
            ruins.append((p["card"], f"HTTP {s}"))
    if ruins:
        for c, m in ruins:
            FA(f"card {c}: {m}")
    else:
        OK(f"{len(alvo)}/{len(alvo)} imagens respondem 200")

    # 3. CTA ------------------------------------------------------------------
    print("\n3. CTA")
    sem = [p["card"] for p in alvo if not (p.get("cta") or sch.get("cta"))]
    if sem:
        FA(f"sem CTA (vao cair em CALL e ignorar URL): {sem}")
    else:
        OK(f"todos os {len(alvo)} com CTA")
        tipos = {(p.get("cta") or sch["cta"])["actionType"] for p in alvo}
        OK(f"actionType: {sorted(tipos)}")
        urls = {(p.get("cta") or sch["cta"]).get("url") for p in alvo} - {None}
        if urls:
            s = http(sorted(urls)[0], "GET")
            (OK if s in (200, 301, 302) else FA)(f"URL do botao responde HTTP {s}")
            if len(urls) == len(alvo):
                OK("utm_content proprio por card (da pra rastrear qual converteu)")
            elif len(urls) == 1:
                AV("mesma URL em todos os posts — sem rastreio por card")

    # 4. workflow -------------------------------------------------------------
    print("\n4. WORKFLOW")
    wfs = gh("api", f"repos/{REPO}/contents/.github/workflows", "--jq", ".[].name")
    cand = [n for n in wfs.splitlines() if slug.split("-")[0] in n]
    if not cand:
        FA(f"nenhum workflow encontrado para {slug}")
    else:
        arq = cand[0]
        y = base64.b64decode(gh("api", f"repos/{REPO}/contents/.github/workflows/{arq}",
                                "--jq", ".content")).decode()
        if slug in y:
            OK(f"{arq} referencia {slug}")
        else:
            FA(f"{arq} nao referencia {slug} — cliente nao esta na matriz")
        if "cron:" in y:
            cron = y.split("cron:")[1].split("\n")[0].split("#")[0].strip().strip("'\" ")
            h = int(cron.split()[1])
            OK(f"cron '{cron}' = {h}h UTC = {h-4}h EDT (verao) / {h-5}h EST (inverno)")
        estado = [l for l in gh("workflow", "list", "--repo", REPO, "--all").splitlines()
                  if arq.replace("post-", "").replace("-daily.yml", "").split("-")[0] in l.lower()
                  or slug.split("-")[0] in l.lower()]
        for l in estado:
            nome, st = l.split("\t")[0], l.split("\t")[1]
            (OK if st == "active" else AV)(f"{nome}: {st}")

    # 5. token ----------------------------------------------------------------
    print("\n5. TOKEN OAUTH")
    aslug = a.auth_slug or slug
    tp = os.path.join(a.auth, aslug, "token.json")
    if not os.path.exists(tp) and "-" in slug:
        aslug = slug.split("-")[0]
        tp = os.path.join(a.auth, aslug, "token.json")
    if not os.path.exists(tp):
        AV(f"token.json local nao encontrado ({tp}) — nao da pra testar daqui. "
           f"O secret no GitHub pode estar certo mesmo assim")
    else:
        cs = client_secret_local(a.auth)
        if not cs:
            FA("client_secret do client 41vlcbi2 nao encontrado em gbp-auth/*/")
        else:
            rt = pickle.load(open(tp, "rb")).refresh_token
            data = urllib.parse.urlencode({
                "grant_type": "refresh_token", "refresh_token": rt,
                "client_id": CLIENT_ID, "client_secret": cs}).encode()
            try:
                at = json.loads(urllib.request.urlopen(urllib.request.Request(
                    "https://oauth2.googleapis.com/token", data=data,
                    method="POST"), timeout=30).read())["access_token"]
                OK("refresh token local troca por access_token")
                acc = sch["account_id"].split("/")[-1]
                req = urllib.request.Request(
                    f"https://mybusinessbusinessinformation.googleapis.com/v1/"
                    f"accounts/{acc}/locations?readMask=name,title&pageSize=100")
                req.add_header("Authorization", f"Bearer {at}")
                locs = json.loads(urllib.request.urlopen(req, timeout=30).read()).get("locations", [])
                alvos = sch.get("location_ids") or [sch.get("location_id")]
                vistos = {l["name"] for l in locs}
                for t in alvos:
                    (OK if t in vistos else FA)(
                        f"token enxerga {t}" if t in vistos
                        else f"token NAO enxerga {t} (ve: {sorted(vistos)})")
            except urllib.error.HTTPError as e:
                err = json.loads(e.read()).get("error", "?")
                dica = {"invalid_grant": "token expirado/revogado — refazer login",
                        "unauthorized_client": "token de OUTRO client — ver 05-troubleshooting",
                        "invalid_client": "client_secret errado"}.get(err, "")
                FA(f"token invalido: {err}. {dica}")

    # 6. mes seguinte ---------------------------------------------------------
    print("\n6. MES SEGUINTE")
    y, m = int(mes[:4]), int(mes[5:7])
    prox = f"{y + (m == 12)}-{(m % 12) + 1:02d}"
    if http(f"{RAW}/{slug}/{prox}/schedule.json") == 200:
        OK(f"{slug}/{prox}/ ja existe")
    else:
        AV(f"{slug}/{prox}/ nao existe — a partir de {prox}-01 o robo fica verde "
           f"com aviso e NAO posta. Sem e-mail. Suba o conteudo antes do dia 1")

    print(f"\n=== RESUMO: {len(ok)} ok | {len(avisos)} avisos | {len(falhas)} falhas ===")
    if falhas:
        print("\nFalhas:")
        for f in falhas:
            print(f"  - {f}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
