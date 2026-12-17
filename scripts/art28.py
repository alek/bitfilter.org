# Figures for article 28 (internet and new media art): python3 scripts/art28.py issues/2/articles/04/images
# Greyscale, no text. Experiment figures read scripts/ar_data.json (ar28.py).
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'ar_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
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

# Cover: a grid of small web pages (outlined windows with text lines); a few behind bright walls.
random.seed(28); im, d = new()
cells = [(c, r) for r in range(4) for c in range(6)]
walled = set(random.sample(cells, 5))
for c, r in cells:
    x, y = 30 + c * 112, 30 + r * 108
    d.rectangle([x, y, x + 96, y + 90], outline=210, width=4)
    d.line([(x, y + 16), (x + 96, y + 16)], fill=210, width=4)
    for k in range(3): d.line([(x + 12, y + 34 + k * 16), (x + 12 + random.randint(30, 70), y + 34 + k * 16)], fill=190, width=4)
    if (c, r) in walled:
        for k in range(0, 96, 16): d.rectangle([x + k, y, x + k + 9, y + 90], fill=HI)
im.save(f'{OUT}/cover.png')

# Collapse: styles surviving vs generation.
A = D['A']
im, d = new(); axes(d)
X = lambda g: x0 + 20 + g / 30 * (x1 - x0 - 40); Y = lambda v: yb - v / 1000 * (yb - yt)
for fresh, mk, dash in [('0.0', 'dot', False), ('0.1', None, True), ('0.3', 'sq', False)]:
    pts = [(X(r['gen']), Y(r['styles'])) for r in A[fresh]]
    poly(d, pts, HI, 5, dash)
    if mk:
        for p in pts[::3]: (dot if mk == 'dot' else sq)(d, p, 7)
im.save(f'{OUT}/collapse.png')

# NFT art sales: 2021-2023 filled, 2024-2025 outlined (no figure published).
im, d = new(); axes(d)
Yn = lambda v: yb - v / 3.1 * (yb - yt)
for i, v in enumerate([2.9, 1.48, 1.2, None, None]):
    xc = x0 + 80 + i * 120
    if v: d.rectangle([xc - 34, Yn(v), xc + 34, yb], fill=HI)
    else: d.rectangle([xc - 34, Yn(0.5), xc + 34, yb], outline=HI, width=5)
im.save(f'{OUT}/nft.png')

# Walls: per category, robots-blocking share (filled) and refusal share (outlined).
S = D['B']['sites']; cats = ['institution', 'festival', 'market', 'press', 'platform', 'tool']
im, d = new(); axes(d)
Yw = lambda v: yb - v * (yb - yt)
for i, c in enumerate(cats):
    sub = [s for s in S if s['category'] == c]
    b = sum(1 for s in sub if s['ai_blocked']) / len(sub); r = sum(1 for s in sub if s['home_status'] in (401, 403)) / len(sub)
    xc = x0 + 60 + i * 100
    if b > 0: d.rectangle([xc - 38, Yw(b), xc - 4, yb], fill=HI)
    else: d.line([(xc - 38, yb - 2), (xc - 4, yb - 2)], fill=HI, width=5)
    if r > 0: d.rectangle([xc + 4, Yw(r), xc + 38, yb], outline=HI, width=5)
im.save(f'{OUT}/walls.png')
print('figures written')
