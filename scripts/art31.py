# Figures for article 31 (MCP servers in practice): python3 scripts/art31.py issues/2/articles/07/images
# Greyscale, no text. tokens.png uses Anthropic's published per-server figures (Nov 2025); the rest are schematics.
import os, sys, math
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
new = lambda w=W, h=H: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (w, h), BG))
def dashed(d, p0, p1, c=AX, step=14, w=4):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)

# Cover: host on the left, lines to a column of servers; one bright.
im, d = new()
d.rectangle([40, 120, 230, 360], outline=MID, width=5, fill=25)
for i in range(7):
    y = 50 + i * 62
    d.rectangle([520, y, 680, y + 40], outline=MID, width=4, fill=30)
    d.line([(230, 240), (520, y + 20)], fill=HI if i == 2 else 80, width=5 if i == 2 else 3)
d.ellipse([105, 205, 165, 265], fill=HI)
im.save(f'{OUT}/cover.png')

# Architecture: host with model and clients; servers local (near) and remote (across a dashed boundary).
im, d = new()
d.rectangle([30, 40, 300, 440], outline=MID, width=5)
d.ellipse([60, 200, 140, 280], fill=HI)
ys = [80, 160, 240, 320, 400]
for i, y in enumerate(ys):
    d.rectangle([190, y - 18, 270, y + 18], outline=MID, width=4, fill=40)
    d.line([(140, 240), (190, y)], fill=90, width=3)
    x = 380 if i < 2 else 600
    d.rectangle([x - 50, y - 24, x + 50, y + 24], outline=HI if i >= 2 else MID, width=4)
    if i < 2: d.line([(270, y), (x - 50, y)], fill=MID, width=4)
    else: dashed(d, (270, y), (x - 50, y), MID, 14, 4)
dashed(d, (480, 30), (480, 450), AX, 16, 3)
im.save(f'{OUT}/arch.png')

# Scale: sticky (left) vs stateless (right).
im, d = new()
for side, x0 in enumerate((20, 380)):
    cl = [(x0 + 30, 80 + i * 80) for i in range(5)]
    lb = (x0 + 150, 240); inst = [(x0 + 290, 120 + i * 120) for i in range(3)]
    d.rectangle([lb[0] - 18, lb[1] - 60, lb[0] + 18, lb[1] + 60], fill=MID)
    for p in inst: d.rectangle([p[0] - 30, p[1] - 30, p[0] + 30, p[1] + 30], outline=MID, width=4)
    for i, c in enumerate(cl):
        d.ellipse([c[0] - 12, c[1] - 12, c[0] + 12, c[1] + 12], fill=HI)
        d.line([c, (lb[0] - 18, lb[1])], fill=80, width=2)
        if side == 0:
            t = inst[[0, 0, 0, 1, 2][i]]; d.line([(lb[0] + 18, lb[1]), t], fill=HI if i < 3 else 120, width=4 if i < 3 else 3)
    if side == 1:
        for p in inst: d.line([(lb[0] + 18, lb[1]), p], fill=HI, width=4)
    else:
        d.rectangle([x0 + 230, 430, x0 + 350, 465], fill=90)
        for p in inst: dashed(d, (p[0], p[1] + 30), (p[0], 430), DIM, 10, 3)
d.line([(360, 30), (360, 450)], fill=DIM, width=2)
im.save(f'{OUT}/scale.png')

# Tokens: Anthropic's per-server definition sizes, Nov 2025 (thousands): GitHub 26, Slack 21, Sentry 3, Grafana 3, Splunk 2.
im, d = new()
d.line([(70, 430), (680, 430)], fill=AX, width=4); d.line([(70, 430), (70, 40)], fill=AX, width=4)
for i, v in enumerate([26, 21, 3, 3, 2]):
    x = 110 + i * 115; y = 430 - v / 28 * 380
    d.rectangle([x, y, x + 80, 430], fill=HI if i < 2 else MID)
for k in (5, 10, 15, 20, 25):
    y = 430 - k / 28 * 380; d.line([(60, y), (70, y)], fill=AX, width=3)
im.save(f'{OUT}/tokens.png')
print('figures written')
