#!/usr/bin/env python3
"""Converte o output da gbp-social-content (.md) em cards.json para o batch.
Extrai: numero, titulo do card, posicao (-> lado left/right), prompt da imagem.
Quebra o titulo em ~2 linhas e deixa 'accent' e 'refs' para o usuario refinar.

Uso: parse_content.py --md conteudo.md --out cards.json
"""
import re, json, argparse


def split_lines(text):
    words = text.split()
    if len(words) <= 3:
        return text
    # quebra equilibrada em 2 linhas
    best, diff = 1, 1e9
    full = sum(len(w) for w in words)
    acc = 0
    for i in range(1, len(words)):
        acc += len(words[i-1])
        d = abs(acc - (full - acc))
        if d < diff:
            diff, best = d, i
    return " ".join(words[:best]) + "|" + " ".join(words[best:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--md", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    txt = open(a.md, encoding="utf-8").read()
    blocks = re.split(r'\n##\s+#(\d+)\s*', txt)
    cards = []
    for i in range(1, len(blocks) - 1, 2):
        n = int(blocks[i]); body = blocks[i+1]
        mt = re.search(r'CARD TEXT \(overlay,\s*([^)]+)\):\*\*\s*\n\s*"([^"]+)"', body)
        mp = re.search(r'PROMPT DE IMAGEM[^\n]*:\*\*\s*\n(.*?)\n\s*\*\*DESCRI', body, re.S)
        pos = (mt.group(1).strip() if mt else "left")
        side = "right" if "right" in pos else "left"   # template forca topo; so importa esq/dir
        title = mt.group(2).strip() if mt else ""
        cards.append({
            "n": n,
            "lines": split_lines(title),
            "accent": "",            # preencher com a palavra-ancora dourada
            "side": side,
            "prompt": (mp.group(1).strip() if mp else ""),
            "refs": [],              # fotos reais do cliente (opcional)
        })
    json.dump(cards, open(a.out, "w"), ensure_ascii=False, indent=1)
    print(f"[parse] {len(cards)} cards -> {a.out}")


if __name__ == "__main__":
    main()
