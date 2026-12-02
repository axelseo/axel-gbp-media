#!/usr/bin/env python3
"""Driver do lote: para cada card -> gera foto (com refs reais se houver) ->
decide estilo -> compoe o titulo. Resumivel (pula cards prontos).

Uso:
  batch.py --brand brand.json --cards cards.json --range 1-15

cards.json: lista de objetos:
  { "n": 1, "lines": "Linha1|Linha2", "accent": "palavra",
    "side": "left", "prompt": "...", "refs": ["/foto1.jpg"], "style": "gradient" }
  (refs e style sao opcionais; style ausente = decisao automatica)
"""
import json, re, sys, argparse, subprocess, pathlib
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
STOP = {"the","a","an","to","of","in","at","for","and","or","that","your","it",
        "no","one","is","what","which","vs","real","store","with"}


def slug(text):
    words = re.sub(r"[^A-Za-z0-9 ]", "", text).split()
    key = [w for w in words if w.lower() not in STOP][:3]
    return "-".join(w.capitalize() for w in key) or "Card"


def corner_brightness(path, side):
    im = Image.open(path).convert("L")
    w, h = im.size
    x0, x1 = (0, int(w*0.55)) if side == "left" else (int(w*0.45), w)
    c = im.crop((x0, 0, x1, int(h*0.5)))         # canto superior (titulo fica no topo)
    return sum(c.getdata()) / (c.width * c.height)


def top_busyness(path, side):
    """Energia de bordas no canto superior do lado dado. Alta = sujeito/detalhe
    (rosto, foco nitido); baixa = fundo vazio/desfocado. Titulo vai no lado de
    MENOR energia, pra nao competir com o elemento principal da foto."""
    im = Image.open(path).convert("L")
    w, h = im.size
    x0, x1 = (0, int(w*0.5)) if side == "left" else (int(w*0.5), w)
    c = im.crop((x0, 0, x1, int(h*0.48))).filter(ImageFilter.FIND_EDGES)
    data = list(c.getdata())
    return sum(data) / len(data)


def pick_side(path):
    bl, br = top_busyness(path, "left"), top_busyness(path, "right")
    side = "left" if bl <= br else "right"
    return side, bl, br


def analyze(path):
    """Energia de bordas por metade. Retorna L,R (esq/dir, altura toda)."""
    im = Image.open(path).convert("L").filter(ImageFilter.FIND_EDGES)
    w, h = im.size
    def e(box):
        d = list(im.crop(box).getdata()); return sum(d) / len(d)
    return e((0, 0, w // 2, h)), e((w // 2, 0, w, h))


def run(card, brand, cards_dir, raw_dir):
    n = card["n"]
    forced_side = card.get("side", "auto")     # "left"/"right" fixa; senao auto
    title_plain = card["lines"].replace("|", " ")
    final = cards_dir / f"{n}_{slug(title_plain)}.png"
    if final.exists():
        print(f"[#{n}] ja existe ({final.name}) - pulando", flush=True); return

    raw = raw_dir / f"{n}_raw.png"
    if not raw.exists():
        cmd = [sys.executable, str(HERE/"gen.py"), "--out", str(raw),
               "--size", "1536x1024", "--prompt", card["prompt"]]
        if card.get("refs"):
            cmd += ["--refs", ",".join(card["refs"])]
        print(f"[#{n}] gerando foto (refs={len(card.get('refs',[]))})...", flush=True)
        if subprocess.run(cmd).returncode != 0 or not raw.exists():
            print(f"[#{n}] FALHA na geracao - parando lote", flush=True); sys.exit(3)

    # layout: modo SPLIT com auto-posicionamento (o compose acha o sujeito e
    # poe o texto na area vazia, ao LADO ou ACIMA dele). 'horizontal' so se o
    # card pedir explicitamente.
    orient = card.get("orient", "split")
    if orient not in ("horizontal", "split"):
        orient = "split"
    side = card.get("side", "left")          # compose ignora no auto-place
    if side not in ("left", "right"):
        side = "left"
    style = card.get("style", "gradient")
    print(f"[#{n}] orient={orient}", flush=True)

    subprocess.run([sys.executable, str(HERE/"compose.py"),
                    "--raw", str(raw), "--out", str(final),
                    "--lines", card["lines"], "--accent", card.get("accent", ""),
                    "--side", side, "--style", style, "--orient", orient,
                    "--brand", str(brand)], check=True)
    print(f"[#{n}] OK -> {final.name}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--brand", required=True)
    ap.add_argument("--cards", required=True)
    ap.add_argument("--range", default="1-30")
    a = ap.parse_args()

    brand_data = json.load(open(a.brand))
    cards_dir = pathlib.Path(brand_data["saida_dir"]).expanduser()
    raw_dir = cards_dir.parent / "_raw"
    cards_dir.mkdir(parents=True, exist_ok=True); raw_dir.mkdir(parents=True, exist_ok=True)

    lo, hi = (int(x) for x in a.range.split("-"))
    cards = {c["n"]: c for c in json.load(open(a.cards))}
    for n in range(lo, hi + 1):
        if n in cards:
            run(cards[n], pathlib.Path(a.brand).resolve(), cards_dir, raw_dir)
    print(f"[batch] concluido cards {lo}-{hi}", flush=True)


if __name__ == "__main__":
    main()
