# Figures for article 4.09: python3 scripts/art57.py issues/4/articles/09/images
# Greyscale, no text, original abstract diagrams (no covers or artworks reproduced).
import os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# Cover: a grid of boxes (collage cells), each holding fragments of found lines; one box at the center glows.
im, d = new(); random.seed(309)
cols, rows, pad = 8, 5, 10
bw, bh = (W - pad * (cols + 1)) / cols, (H - pad * (rows + 1)) / rows
for r in range(rows):
    for c in range(cols):
        x0, y0 = pad + c * (bw + pad), pad + r * (bh + pad); x1, y1 = x0 + bw, y0 + bh
        center = (r, c) == (2, 4)
        d.rectangle([x0, y0, x1, y1], outline=HI if center else DIM, width=3 if center else 2)
        if center:
            d.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], fill=MID)
            d.ellipse([x0 + bw / 2 - 14, y0 + bh / 2 - 14, x0 + bw / 2 + 14, y0 + bh / 2 + 14], fill=HI)
            continue
        for k in range(random.randint(1, 4)):          # fragments: short lines, arcs, dots
            t = random.random()
            if t < 0.45:
                yy = y0 + 10 + random.random() * (bh - 20); xa = x0 + 8 + random.random() * bw * 0.4
                d.line([(xa, yy), (min(x1 - 8, xa + 15 + random.random() * bw * 0.6), yy)], fill=random.choice([DIM, AX, MID]), width=3)
            elif t < 0.75:
                rr = 6 + random.random() * 16; cx, cy = x0 + rr + 6 + random.random() * (bw - 2 * rr - 12), y0 + rr + 6 + random.random() * (bh - 2 * rr - 12)
                d.arc([cx - rr, cy - rr, cx + rr, cy + rr], random.randint(0, 180), random.randint(190, 360), fill=AX, width=2)
            else:
                cx, cy = x0 + 10 + random.random() * (bw - 20), y0 + 10 + random.random() * (bh - 20)
                d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=MID)
im.save(f'{OUT}/cover.png')

# Erasure: an original column of lines fades as it is read (left); copies branch off and persist (right).
im, d = new()
n = 14
for i in range(n):
    y = 40 + i * 29; v = int(HI * (1 - i / (n - 1)) ** 1.4)
    d.line([(60, y), (60 + 150 + (i * 37) % 60, y)], fill=max(v, 12), width=6)
d.rectangle([40, 24, 290, 452], outline=DIM, width=2)
random.seed(1992)
for k in range(9):
    sy = 40 + random.randint(0, 6) * 29
    tx, ty = 380 + (k % 3) * 110, 50 + (k // 3) * 140
    d.line([(295, sy), (tx - 10, ty + 40)], fill=DIM, width=2)
    d.rectangle([tx, ty, tx + 90, ty + 100], outline=AX, width=2)
    for j in range(5):
        d.line([(tx + 10, ty + 14 + j * 18), (tx + 30 + ((j * 13 + k * 7) % 50), ty + 14 + j * 18)], fill=MID, width=3)
im.save(f'{OUT}/erasure.png')
print('ok')
