#!/usr/bin/env python3
"""Monta um contact sheet (mosaico) de todos os cards de uma pasta.
Uso: mosaic.py --dir /caminho/cards --out contact-sheet.png
"""
import glob, os, re, argparse
from PIL import Image


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    cards = sorted(glob.glob(os.path.join(a.dir, "*.png")),
                   key=lambda p: int((re.match(r"(\d+)", os.path.basename(p)) or re.match("(0)", "0")).group(1)))
    if not cards:
        print("sem cards"); return
    cols = 3
    rows = (len(cards) + cols - 1) // cols
    tw, th, pad = 400, 300, 10
    W = cols*tw + (cols+1)*pad
    H = rows*th + (rows+1)*pad
    sheet = Image.new("RGB", (W, H), (24, 28, 32))
    for i, p in enumerate(cards):
        im = Image.open(p).resize((tw, th), Image.LANCZOS)
        r, c = divmod(i, cols)
        sheet.paste(im, (pad + c*(tw+pad), pad + r*(th+pad)))
    sheet.save(a.out)
    print(f"[mosaic] {a.out} {sheet.size} ({len(cards)} cards)")


if __name__ == "__main__":
    main()
