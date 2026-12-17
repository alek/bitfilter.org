# Figures for article 29 (sparse autoencoders): python3 scripts/art29.py issues/2/articles/05/images
# Greyscale, no text.
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
HERE = os.path.dirname(os.path.abspath(__file__))
new = lambda w=W, h=H: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (w, h), BG))
x0, x1, yb, yt = 70, 680, 430, 40
def dashed(d, p0, p1, c=AX, step=14, w=4):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def poly(d, pts, c=HI, w=5, dash=False):
    for p, q in zip(pts, pts[1:]):
        if dash: dashed(d, p, q, c, 12, w)
        else: d.line([p, q], fill=c, width=w)
def axes(d): d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
def dot(d, p, r=8, c=HI): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def sq(d, p, r=8, c=HI): d.rectangle([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def ring(d, p, r=8, c=HI): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], outline=c, width=4)

# Cover: a dense column (an activation) opening into a wide, mostly dark row of latents with a few bright ones.
random.seed(29); im, d = new()
for i in range(12):
    y = 60 + i * 30; v = random.randint(90, 230)
    d.rectangle([40, y, 40 + 24 + v // 4, y + 20], fill=v)
cols = 26; on = set(random.sample(range(cols * 6), 9))
for r in range(6):
    for c in range(cols):
        x, y = 200 + c * 19, 70 + r * 58; k = r * cols + c
        if k in on: d.rectangle([x, y - 18, x + 13, y + 30], fill=HI)
        else: d.rectangle([x, y + 22, x + 13, y + 30], fill=60)
for k in on:
    r, c = divmod(k, cols); d.line([(130, 240), (200 + c * 19 + 6, 70 + r * 58 + 6)], fill=110, width=2)
im.save(f'{OUT}/cover.png')

# Superposition: five arrows as a pentagon in a circle.
im, d = new(480, 480); c = (240, 240); R = 170
d.ellipse([c[0] - R - 20, c[1] - R - 20, c[0] + R + 20, c[1] + R + 20], outline=DIM, width=3)
tips = []
for i in range(5):
    t = -math.pi / 2 + i * 2 * math.pi / 5; p = (c[0] + R * math.cos(t), c[1] + R * math.sin(t)); tips.append(p)
    d.line([c, p], fill=HI, width=7)
    for s in (-1, 1):
        u = t + math.pi + s * 0.4; d.line([p, (p[0] + 26 * math.cos(u), p[1] + 26 * math.sin(u))], fill=HI, width=7)
dashed(d, tips[0], tips[1], MID, 12, 4)
dot(d, c, 9)
im.save(f'{OUT}/superposition.png')

# SAE schematic: narrow column -> wide sparse row -> narrow column.
random.seed(3); im, d = new()
def column(xc):
    for i in range(14): d.rectangle([xc - 14, 30 + i * 30, xc + 14, 30 + i * 30 + 22], outline=MID, width=3, fill=random.choice([40, 80, 120]))
column(70); column(650)
hot = set(random.sample(range(36), 5))
for k in range(36):
    x = 150 + k * 12.5
    if k in hot:
        d.rectangle([x, 120, x + 8, 360], fill=HI)
        d.line([(84, 240), (x + 4, 240)], fill=90, width=2); d.line([(x + 4, 240), (636, 240)], fill=90, width=2)
    else: d.rectangle([x, 230, x + 8, 250], fill=55)
im.save(f'{OUT}/sae.png')

# Scale: features (log) against date.
im, d = new(); axes(d)
X = lambda yr: x0 + 30 + (yr - 2023.5) / 2.2 * (x1 - x0 - 60)
Y = lambda n: yb - (math.log10(n) - 3) / 5 * (yb - yt)
for yr, n in [(2023.70, 1024), (2023.76, 131072), (2024.42, 16.8e6), (2024.39, 33.5e6), (2025.24, 30e6)]:
    dot(d, (X(yr), Y(n)), 10)
for e in range(3, 9): d.line([(x0 - 10, Y(10 ** e)), (x0, Y(10 ** e))], fill=AX, width=3)
im.save(f'{OUT}/scale.png')

# AxBench concept detection AUROC.
im, d = new(); axes(d)
Ya = lambda v: yb - (v - 0.5) / 0.5 * (yb - yt)
for i, v in enumerate([0.942, 0.940, 0.938, 0.695]):
    xc = x0 + 90 + i * 150
    if i < 3: d.rectangle([xc - 45, Ya(v), xc + 45, yb], fill=HI)
    else: d.rectangle([xc - 45, Ya(v), xc + 45, yb], outline=HI, width=6)
im.save(f'{OUT}/axbench.png')

print('figures written')
