#!/usr/bin/env python3
"""Compoe o titulo (overlay) sobre a foto, aplicando a marca do cliente.
Template fixo: titulo SEMPRE no topo, fonte grande, scrim de contraste garantido,
palavra-ancora em destaque. Le cores/fonte de um brand.json.

Uso:
  compose.py --raw FOTO --out CARD.png --lines "Linha1|Linha2" \
             --accent "palavra" --side left|right --style gradient|panel \
             --brand brand.json
"""
import sys, json, argparse, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 900   # formato GBP


def hexrgb(s, default):
    s = (s or "").lstrip("#")
    if len(s) != 6:
        return default
    return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))


def rounded_panel(base, box, radius, fill):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(box, radius=radius, fill=fill)
    return Image.alpha_composite(base, layer)


def soft_scrim(base, text_box, corner, color, alpha=224, blur=78, bleed=160, pad=52):
    """Scrim de bordas borradas que cobre o bloco de texto e sangra pro canto."""
    bw, bh = base.size
    tx0, ty0, tx1, ty1 = text_box
    left   = -bleed if "left" in corner else tx0 - pad
    right  = tx1 + pad if "left" in corner else bw + bleed
    top    = -bleed if "top" in corner else ty0 - pad
    bottom = ty1 + pad if "top" in corner else bh + bleed
    layer = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(layer).rounded_rectangle([left, top, right, bottom], radius=70, fill=alpha)
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    col = Image.new("RGBA", (bw, bh), (*color, 0))
    col.putalpha(layer)
    return Image.alpha_composite(base, col)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lines", required=True, help='linhas separadas por |')
    ap.add_argument("--accent", default="")
    ap.add_argument("--side", default="left", choices=["left", "right"])
    ap.add_argument("--style", default="gradient", choices=["gradient", "panel"])
    ap.add_argument("--orient", default="horizontal", choices=["horizontal", "split"])
    ap.add_argument("--brand", required=True)
    a = ap.parse_args()

    brand = json.load(open(a.brand))
    TEAL  = hexrgb(brand.get("cor_principal"), (31, 46, 53))
    GOLD  = hexrgb(brand.get("cor_acento"),    (201, 162, 92))
    WHITE = hexrgb(brand.get("cor_texto"),     (245, 243, 238))
    font_path = brand.get("fonte_titulo")
    if not font_path or not pathlib.Path(font_path).exists():
        sys.exit(f"[compose] fonte_titulo invalida no brand.json: {font_path}")

    LINES = [l for l in a.lines.split("|") if l.strip()]
    # REGRA FIXA: titulo SEMPRE no topo. Mantem o lado esq/dir.
    POS = f"top-{a.side}"

    # --- recorta foto para 1200x900, ancorando no lado do texto ---
    im = Image.open(a.raw).convert("RGB")
    if im.width / im.height > W / H:
        new_w = int(im.height * W / H)
        left = 0 if a.side == "left" else im.width - new_w
        im = im.crop((left, 0, left + new_w, im.height))
    else:
        new_h = int(im.width / (W / H))
        top = (im.height - new_h) // 2
        im = im.crop((0, top, im.width, top + new_h))
    im = im.resize((W, H), Image.LANCZOS)
    draw = ImageDraw.Draw(im, "RGBA")
    acc = set(w for w in a.accent.strip().lower().split() if w)

    # ===== MODO SPLIT: foto INTEIRA + texto lateral centralizado com sombra =====
    # Mantem a imagem inteira (sem painel solido). Titulo HORIZONTAL grande +
    # botao, posicionados no lado VAZIO e centralizados na vertical, sobre um
    # scrim suave (sombra) que garante o contraste. Texto branco + ancora.
    if a.orient == "split":
        BTN   = hexrgb(brand.get("cor_botao") or brand.get("cor_acento"), (100, 125, 80))
        BTN_T = hexrgb(brand.get("cor_botao_texto"), (255, 255, 255))
        cta   = brand.get("cta", "Book Your Appointment")
        M = 70

        # 1) mede a MARGEM VAZIA (faixa lisa/desfocada) a partir de cada borda.
        #    Uma faixa e "vazia" enquanto a energia de bordas fica baixa; para
        #    ao encontrar um trecho sustentado de detalhe (o sujeito). Robusto
        #    a pontos fortes isolados (dentes/olhos) e a ruido de fundo.
        gw, gh = 200, 150
        gmap = im.convert("L").filter(ImageFilter.FIND_EDGES).resize((gw, gh))
        gp = gmap.load()
        colE = [sum(gp[x, y] for y in range(gh)) for x in range(gw)]
        rowE = [sum(gp[x, y] for x in range(gw)) for y in range(gh)]

        def empty_margin(seq, n, rev, frac=0.16, need=4):
            ethr = frac * (max(seq) or 1)
            order = range(n - 1, -1, -1) if rev else range(n)
            margin = 0; busy = 0
            for k, i in enumerate(order):
                if seq[i] < ethr:
                    margin = k + 1; busy = 0
                else:
                    busy += 1
                    if busy >= need:
                        break
            return margin

        eL = (empty_margin(colE, gw, False) / gw) * W      # vazio a esquerda
        eR = (empty_margin(colE, gw, True) / gw) * W       # vazio a direita
        eT = (empty_margin(rowE, gh, False) / gh) * H      # vazio em cima

        if max(eL, eR) >= 340:                       # ha folga LATERAL -> texto ao lado
            if eL >= eR:
                place, zx0, zx1 = "left", M, int(eL) - 44
            else:
                place, zx0, zx1 = "right", W - int(eR) + 44, W - M
            zy0, zy1, valign = M, H - M, "center"
        else:                                        # sujeito largo -> texto ACIMA
            place, zx0, zx1 = "top", M, W - M
            zy0, zy1, valign = M, max(M + 210, int(eT) - 40), "top"
        zw = max(280, zx1 - zx0)
        zh = max(200, zy1 - zy0)

        # 2) quebra automatica do titulo p/ caber na area vazia, maior fonte possivel
        def wrap(words, font):
            lines, cur = [], ""
            for w in words:
                t = (cur + " " + w).strip()
                if not cur or draw.textlength(t, font=font) <= zw:
                    cur = t
                else:
                    lines.append(cur); cur = w
            if cur:
                lines.append(cur)
            return lines

        words = " ".join(LINES).split()
        pick = None
        for size in range(140, 54, -2):
            font = ImageFont.truetype(font_path, size)
            lines = wrap(words, font)
            if any(draw.textlength(l, font=font) > zw for l in lines) or len(lines) > 4:
                continue
            line_h = int(size * 1.12); title_h = line_h * len(lines)
            bsize = max(30, int(size * 0.34)); bfont = ImageFont.truetype(font_path, bsize)
            bpx, bpy = int(bsize * 1.05), int(bsize * 0.6)
            bw = int(draw.textlength(cta, font=bfont) + 2 * bpx); bh = int(bsize + 2 * bpy)
            gap = int(size * 0.6)
            if bw <= zw and title_h + gap + bh <= zh:
                pick = (font, lines, line_h, title_h, bsize, bfont, bpx, bpy, bw, bh, gap)
                break
        if pick is None:                    # fallback minimo
            size = 56; font = ImageFont.truetype(font_path, size); lines = wrap(words, font)
            line_h = int(size * 1.12); title_h = line_h * len(lines)
            bsize = 30; bfont = ImageFont.truetype(font_path, bsize); bpx, bpy = 32, 18
            bw = int(draw.textlength(cta, font=bfont) + 2 * bpx); bh = int(bsize + 2 * bpy); gap = 34
            pick = (font, lines, line_h, title_h, bsize, bfont, bpx, bpy, bw, bh, gap)
        font, lines, line_h, title_h, bsize, bfont, bpx, bpy, bw, bh, gap = pick

        block_w = max(int(max(draw.textlength(l, font=font) for l in lines)), bw)
        block_h = title_h + gap + bh
        tx = zx0
        ty = zy0 if valign == "top" else max(zy0, (zy0 + zy1 - block_h) // 2)

        # 3) sombra/scrim suave atras do bloco, sangra pro lado/topo vazio
        box = (tx, ty, tx + block_w, ty + block_h)
        im = im.convert("RGBA")
        im = soft_scrim(im, box, place, TEAL, alpha=205, blur=92, bleed=240, pad=70)
        im = im.convert("RGB")
        draw = ImageDraw.Draw(im, "RGBA")

        y = ty
        for line in lines:
            x = tx
            for word in line.split(" "):
                color = GOLD if word.strip(",.!?:;").lower() in acc else WHITE
                draw.text((x + 2, y + 3), word, font=font, fill=(0, 0, 0, 130))
                draw.text((x, y), word, font=font, fill=color)
                x += draw.textlength(word + " ", font=font)
            y += line_h
        by = ty + title_h + gap
        draw.rounded_rectangle([tx, by, tx + bw, by + bh], radius=bh // 2, fill=BTN)
        draw.text((tx + bpx, by + bpy - int(bsize * 0.06)), cta, font=bfont, fill=BTN_T)
        pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        im.save(a.out, "PNG")
        print(f"[compose] OK: {a.out} ({W}x{H}) split place={place} zona={zw}x{zh} linhas={len(lines)}")
        return

    # --- fonte grande que caiba na largura ---
    margin, max_text_w = 64, int(W * 0.66)
    size = 126
    while size > 60:
        font = ImageFont.truetype(font_path, size)
        widths = [draw.textlength(l, font=font) for l in LINES]
        if max(widths) <= max_text_w:
            break
        size -= 2
    line_h = int(size * 1.12)
    block_h = line_h * len(LINES)
    block_w = int(max(widths))

    y0 = margin
    x0 = margin if a.side == "left" else W - margin - block_w
    corner = f"top-{a.side}"

    # --- contraste garantido (2 estilos) ---
    im = im.convert("RGBA")
    if a.style == "gradient":
        im = soft_scrim(im, (x0, y0, x0 + block_w, y0 + block_h), corner, TEAL)
    else:
        scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(scrim)
        fade = int(W * 0.6)
        for i in range(W):
            d = i if a.side == "left" else (W - 1 - i)
            alpha = int(95 * max(0, 1 - d / fade))
            sd.line([(i, 0), (i, H)], fill=(*TEAL, alpha))
        im = Image.alpha_composite(im, scrim)
        im = rounded_panel(im, (x0 - 42, y0 - 34, x0 + block_w + 42, y0 + block_h + 34),
                           radius=28, fill=(*TEAL, 222))
    im = im.convert("RGB")
    draw = ImageDraw.Draw(im, "RGBA")

    # --- desenhar texto, palavra(s)-ancora em destaque ---
    acc = set(w for w in a.accent.strip().lower().split() if w)
    y = y0
    for line in LINES:
        x = x0
        for word in line.split(" "):
            color = GOLD if word.strip(",.!?:;").lower() in acc else WHITE
            draw.text((x + 2, y + 2), word, font=font, fill=(0, 0, 0, 110))
            draw.text((x, y), word, font=font, fill=color)
            x += draw.textlength(word + " ", font=font)
        y += line_h

    pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    im.save(a.out, "PNG")
    print(f"[compose] OK: {a.out} ({W}x{H}) estilo={a.style} lado={a.side}")


if __name__ == "__main__":
    main()
