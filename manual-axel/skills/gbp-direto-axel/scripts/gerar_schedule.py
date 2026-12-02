#!/usr/bin/env python3
"""
gerar_schedule.py — monta a pasta <slug>/<YYYY-MM>/ do mes: renomeia os cards
para nomes seguros, escreve o schedule.json com CTA por card e valida tudo.

Conferir o material antes (nao escreve nada):
    python3 gerar_schedule.py --conferir \\
        --origem "<pasta da loja>" --cards "<pasta dos cards>"

Gerar:
    python3 gerar_schedule.py \\
        --slug adriana-salem --mes 2026-09 \\
        --origem "<pasta da loja>" --cards "<pasta dos cards>" \\
        --account "accounts/106..." --location "locations/270..." \\
        --cta-tipo BOOK --cta-url "https://...?utm_source=gbp&utm_medium=post&utm_campaign=..." \\
        --destino "<clone do repo>/adriana-salem/2026-09"

Fontes de texto aceitas, nesta ordem:
  1. cards.json  -> lista em "cards", cada item com "n" e "description"
  2. descricoes.txt -> blocos separados por linhas "#1", "#2", ...

As imagens sao casadas pelo INDICE n, nao pelo campo "file" do cards.json —
esse campo costuma nao bater com o nome real do arquivo.
"""
import argparse, calendar, json, os, re, shutil, sys, unicodedata

LIMITE_DESC = 1500
TIPOS_CTA = {"BOOK", "ORDER", "SHOP", "LEARN_MORE", "SIGN_UP", "CALL"}


def erro(m):
    print(f"ERRO: {m}", file=sys.stderr)
    sys.exit(1)


def ler_descricoes(origem):
    """Devolve {n: texto}."""
    cj = os.path.join(origem, "cards.json")
    if os.path.exists(cj):
        d = json.load(open(cj, encoding="utf-8"))
        cards = d["cards"] if isinstance(d, dict) else d
        out = {int(c["n"]): c["description"].strip()
               for c in cards if c.get("description", "").strip()}
        if out:
            return out, "cards.json"

    dt = os.path.join(origem, "descricoes.txt")
    if os.path.exists(dt):
        txt = open(dt, encoding="utf-8").read()
        blocos = re.split(r"^#(\d+)\s*$", txt, flags=re.M)[1:]
        out = {int(blocos[i]): blocos[i + 1].strip().strip("-").strip()
               for i in range(0, len(blocos) - 1, 2)}
        if out:
            return out, "descricoes.txt"

    erro(f"nenhuma fonte de texto em {origem} (esperava cards.json ou descricoes.txt)")


def listar_cards(pasta):
    """Devolve {n: caminho}, extraindo o numero do nome do arquivo."""
    out = {}
    for f in sorted(os.listdir(pasta)):
        if not f.lower().endswith((".png", ".jpg", ".jpeg")):
            continue
        m = re.search(r"(\d+)", f)
        if m:
            out[int(m.group(1))] = os.path.join(pasta, f)
    return out


def seguro(nome):
    n = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9._-]", "", n.replace(" ", ""))


def conferir(descs, cards, fonte):
    print(f"\nFonte dos textos: {fonte}")
    print(f"Descricoes: {len(descs)}  (n de {min(descs)} a {max(descs)})")
    print(f"Cards:      {len(cards)}  (n de {min(cards)} a {max(cards)})" if cards
          else "Cards:      0")

    problemas = []
    faltam_card = sorted(set(descs) - set(cards))
    faltam_txt = sorted(set(cards) - set(descs))
    if faltam_card:
        problemas.append(f"sem imagem: cards {faltam_card}")
    if faltam_txt:
        problemas.append(f"sem texto: cards {faltam_txt}")

    longos = [n for n, t in descs.items() if len(t) > LIMITE_DESC]
    if longos:
        problemas.append(f"descricao acima de {LIMITE_DESC} chars: {longos}")
    vazios = [n for n, t in descs.items() if not t.strip()]
    if vazios:
        problemas.append(f"descricao vazia: {vazios}")
    espacos = [os.path.basename(p) for p in cards.values()
               if " " in os.path.basename(p) or any(ord(c) > 127 for c in os.path.basename(p))]
    if espacos:
        print(f"\nNomes com espaco/acento (serao renomeados): {len(espacos)} arquivos")

    if problemas:
        print("\nPROBLEMAS:")
        for p in problemas:
            print(f"  - {p}")
    else:
        print("\nMaterial consistente.")
    return not problemas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--conferir", action="store_true")
    ap.add_argument("--origem", required=True, help="pasta com cards.json/descricoes.txt")
    ap.add_argument("--cards", required=True, help="pasta com as imagens")
    ap.add_argument("--slug"); ap.add_argument("--mes")
    ap.add_argument("--account"); ap.add_argument("--location")
    ap.add_argument("--locations", nargs="*", default=None,
                    help="varias lojas com o MESMO post")
    ap.add_argument("--nome", default=None)
    ap.add_argument("--idioma", default="en-US")
    ap.add_argument("--cta-tipo", default=None)
    ap.add_argument("--cta-url", default=None)
    ap.add_argument("--destino")
    ap.add_argument("--inicio-dia", type=int, default=1,
                    help="dia do mes em que o card 1 e postado (padrao 1)")
    a = ap.parse_args()

    descs, fonte = ler_descricoes(a.origem)
    cards = listar_cards(a.cards)

    if a.conferir:
        sys.exit(0 if conferir(descs, cards, fonte) else 1)

    for req in ("slug", "mes", "account", "destino"):
        if not getattr(a, req):
            erro(f"--{req} e obrigatorio para gerar")
    if not a.location and not a.locations:
        erro("informe --location ou --locations")
    if not a.cta_tipo:
        erro("--cta-tipo e obrigatorio. Pergunte ao Daniel qual botao. "
             f"Opcoes: {sorted(TIPOS_CTA)}")
    if a.cta_tipo not in TIPOS_CTA:
        erro(f"--cta-tipo invalido: {a.cta_tipo}. Opcoes: {sorted(TIPOS_CTA)}")
    if a.cta_tipo != "CALL" and not a.cta_url:
        erro(f"{a.cta_tipo} exige --cta-url (so CALL dispensa)")

    conferir(descs, cards, fonte)

    ano, mes_n = int(a.mes[:4]), int(a.mes[5:7])
    dias_no_mes = calendar.monthrange(ano, mes_n)[1]
    os.makedirs(a.destino, exist_ok=True)

    posts, pulados = [], []
    for n in sorted(descs):
        if n not in cards:
            pulados.append(n)
            continue
        dia = a.inicio_dia + (n - 1)
        if dia > dias_no_mes:
            pulados.append(n)
            continue

        ext = os.path.splitext(cards[n])[1].lower()
        filename = f"CARD{n:02d}{ext}"
        shutil.copy2(cards[n], os.path.join(a.destino, filename))

        p = {"date": f"{a.mes}-{dia:02d}", "card": n, "filename": filename,
             "description": descs[n]}
        if a.cta_tipo == "CALL":
            p["cta"] = {"actionType": "CALL"}
        else:
            sep = "&" if "?" in a.cta_url else "?"
            p["cta"] = {"actionType": a.cta_tipo,
                        "url": f"{a.cta_url}{sep}utm_content=card-{n}"}
        posts.append(p)

    if not posts:
        erro("nenhum post gerado")

    sch = {"nome": a.nome or a.slug,
           "github_username": "axelseo", "repo": "axel-gbp-media",
           "account_id": a.account,
           "language": a.idioma,
           "data_inicio": posts[0]["date"], "data_fim": posts[-1]["date"],
           "total_posts": len(posts)}
    if a.locations:
        sch["location_ids"] = a.locations
    else:
        sch["location_id"] = a.location
    sch["cta"] = ({"actionType": "CALL"} if a.cta_tipo == "CALL"
                  else {"actionType": a.cta_tipo, "url": a.cta_url})
    sch["posts"] = posts

    caminho = os.path.join(a.destino, "schedule.json")
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(sch, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # validacao final -------------------------------------------------------
    v = json.load(open(caminho, encoding="utf-8"))
    ds = [p["date"] for p in v["posts"]]
    assert len(set(ds)) == len(ds), "datas duplicadas"
    for p in v["posts"]:
        assert os.path.exists(os.path.join(a.destino, p["filename"])), p["filename"]
        assert " " not in p["filename"], p["filename"]
        assert len(p["description"]) <= LIMITE_DESC, p["card"]
        assert p["cta"]["actionType"] in TIPOS_CTA

    print(f"\n{len(posts)} posts -> {caminho}")
    print(f"   {posts[0]['date']} (card {posts[0]['card']}) "
          f"-> {posts[-1]['date']} (card {posts[-1]['card']})")
    print(f"   botao {a.cta_tipo}" + (f" | utm_content=card-N por post" if a.cta_tipo != "CALL" else ""))
    if pulados:
        print(f"   NAO entraram (sem imagem ou fora do mes): cards {pulados}")
    print("\nProximo: commit + push, depois checkup.py")


if __name__ == "__main__":
    main()
