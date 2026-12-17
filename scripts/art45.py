# Figures for article 3.09: python3 scripts/art45.py issues/3/articles/09/images
# Greyscale, no text. Data from scripts/demo45_out.json.
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo45_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def frame(d): d.line([(60, 430), (690, 430)], fill=AX, width=4); d.line([(60, 430), (60, 40)], fill=AX, width=4)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def hgrid(d, ys):
    for y in ys: d.line([(50, y), (60, y)], fill=AX, width=3); dashed(d, (65, y), (690, y), 40, 12, 1)

# Cover: a syntax tree whose leaves fall into a row of tokens, some of them blocked (a grammar mask).
im, d = new()
import random; random.seed(13)
def tree(x, y, w, depth):
    if depth == 0:
        d.line([(x, y), (x, 400)], fill=DIM + 20, width=2); return
    kids = 2 if depth > 1 else 3
    for k in range(kids):
        cx = x - w / 2 + w * (k + .5) / kids; cy = y + 70
        d.line([(x, y), (cx, cy)], fill=MID, width=3); tree(cx, cy, w / kids, depth - 1)
    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=HI)
tree(360, 60, 620, 4)
for k in range(40):
    x0 = 30 + k * 16.5; blocked = random.random() < .3
    d.rectangle([x0, 405, x0 + 11, 440], fill=DIM if blocked else HI)
im.save(f'{OUT}/cover.png')

# Tokens per spelling (o200k), bars in table order.
im, d = new(); frame(d)
T = D['tokens']; ks = list(T); vals = [T[k]['o200k (GPT-4o)'] for k in ks]; top = max(vals) * 1.1
fy = lambda v: 430 - v / top * 380
hgrid(d, [fy(top * f) for f in (.25, .5, .75)])
for i, v in enumerate(vals):
    x = 95 + i * 120; d.rectangle([x, fy(v), x + 70, 430], fill=HI if i == 0 else MID)
im.save(f'{OUT}/tokens.png')

# Pass counts after 0, 1 and 2 repair rounds: Python (rich), Tern (structured), Tern (bare).
im, d = new(); frame(d)
G = D['gen']; N = D['n_tasks']; fy = lambda v: 430 - v / N * 380
hgrid(d, [fy(N * f) for f in (.25, .5, .75, 1)])
conds = [('python/rich', HI), ('tern/rich', MID), ('tern/bare', DIM + 30)]
for j, (k, c) in enumerate(conds):
    pts = [(110 + r * 260, fy(G[k][f])) for r, f in enumerate(('first', 'after1', 'after2'))]
    if j == 2:
        for p0, p1 in zip(pts, pts[1:]): dashed(d, p0, p1, c, 16, 5)
    else: d.line(pts, fill=c, width=5)
    for p in pts: d.ellipse([p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9], fill=c)
im.save(f'{OUT}/repair.png')

# Toy grammar decoding: true conditional (bright) vs masked decoding (mid) for the top strings.
im, d = new(); frame(d)
top = D['gad']['top']; mx = max(max(x['cond'], x['masked']) for x in top) * 1.15; fy = lambda v: 430 - v / mx * 380
hgrid(d, [fy(mx * f) for f in (.25, .5, .75)])
for i, x in enumerate(top):
    x0 = 90 + i * 122
    d.rectangle([x0, fy(x['cond']), x0 + 45, 430], fill=HI); d.rectangle([x0 + 50, fy(x['masked']), x0 + 95, 430], fill=MID)
im.save(f'{OUT}/gad.png')
print('ok')
