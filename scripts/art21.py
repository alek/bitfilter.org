# Figures for article 21 (type theory and category theory): python3 scripts/art21.py issues/21/images
# Greyscale, no text. Data figures read scripts/tt_data.json (tt21.py).
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, 'tt_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
def dashed(d, p0, p1, c=AX, step=14, w=4):
    (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0), (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)], fill=c, width=w)
def arrow(d, p, q, c=HI, w=5, dash=False, head=18, shrink=22):
    (x0, y0), (x1, y1) = p, q; L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    a0 = (x0 + ux * shrink, y0 + uy * shrink); a1 = (x1 - ux * shrink, y1 - uy * shrink)
    (dashed(d, a0, a1, c, w=w) if dash else d.line([a0, a1], fill=c, width=w))
    bx, by = a1[0] - ux * head, a1[1] - uy * head
    d.polygon([a1, (bx - uy * head * .5, by + ux * head * .5), (bx + uy * head * .5, by - ux * head * .5)], fill=c)
def dot(d, p, r=11, c=HI): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)

# Cover: a lattice of points joined by arrows, a grid of commuting squares, with one highlighted square.
im, d = new(); random.seed(21)
G = [(80 + i * 140, 70 + j * 115) for j in range(4) for i in range(5)]
P = lambda i, j: (80 + i * 140, 70 + j * 115)
for j in range(4):
    for i in range(5):
        hl_h = (i, j) in ((1, 1), (1, 2)); hl_v = (i, j) in ((1, 1), (2, 1))
        if i < 4: arrow(d, P(i, j), P(i + 1, j), HI, 7 if hl_h else 4, head=16, shrink=18)
        if j < 3: arrow(d, P(i, j), P(i, j + 1), HI, 7 if hl_v else 4, head=16, shrink=18)
for i in range(5):
    for j in range(4): dot(d, P(i, j), 8 if not (1 <= i <= 2 and 1 <= j <= 2) else 13, HI)
im.save(f'{OUT}/cover.png')

# Commuting square.
im, d = new()
A, B, C, D = (190, 110), (530, 110), (190, 370), (530, 370)
for p in (A, B, C, D): dot(d, p, 14)
arrow(d, A, B); arrow(d, B, D); arrow(d, A, C); arrow(d, C, D)
arrow(d, A, D, HI, 5, dash=True, shrink=30)
im.save(f'{OUT}/square.png')

# Circle as a higher inductive type: base point and a loop.
im, d = new()
cx, cy, r = 360, 250, 165
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=HI, width=7)
bp = (cx, cy + r); dot(d, bp, 18)
# arrowhead on loop, at the top, pointing left (counterclockwise from base on the right side)
tx, ty = cx, cy - r
d.polygon([(tx - 26, ty), (tx + 4, ty - 17), (tx + 4, ty + 17)], fill=HI)
im.save(f'{OUT}/circle.png')

# Cube with an open top: Kan filling.
im, d = new()
o = (40, -40)
F = [(200, 380), (440, 380), (440, 160), (200, 160)]
Bk = [(x + 110, y - 90) for x, y in F]
bright = [(F[0], F[1]), (F[0], F[3]), (F[1], F[2]), (Bk[0], Bk[1]), (Bk[0], Bk[3]), (Bk[1], Bk[2]), (F[0], Bk[0]), (F[1], Bk[1])]
for p, q in bright: d.line([p, q], fill=HI, width=6)
for p, q in [(F[3], F[2]), (Bk[3], Bk[2]), (F[3], Bk[3]), (F[2], Bk[2])]: dashed(d, p, q, MID, w=5)
for p in F + Bk: dot(d, p, 9, HI)
im.save(f'{OUT}/cube.png')

# Inner horn: two composable arrows and the dashed composite.
im, d = new()
X, Y, Z = (150, 380), (360, 110), (570, 380)
for p in (X, Y, Z): dot(d, p, 15)
arrow(d, X, Y); arrow(d, Y, Z); arrow(d, X, Z, MID, 5, dash=True)
# a faint fill suggesting the 2-simplex
d.polygon([(X[0] + 60, X[1] - 30), (Y[0], Y[1] + 80), (Z[0] - 60, Z[1] - 30)], fill=40)
im.save(f'{OUT}/horn.png')

# Mathlib theorems, four bars.
im, d = new()
x0, x1, yb, yt = 70, 680, 430, 40
d.line([(x0, yb), (x1, yb)], fill=AX, width=4)
vals = [153203, 178576, 252450, 293310]; mx = 320000
bw = (x1 - x0) / len(vals)
for i, v in enumerate(vals):
    d.rectangle([x0 + i * bw + 30, yb - v / mx * (yb - yt), x0 + (i + 1) * bw - 30, yb], fill=HI if i == len(vals) - 1 else MID)
im.save(f'{OUT}/mathlib.png')

# Curry-Howard ratio: intuitionistic / classical vs size, one line per k (k>=2).
CH = T['curry_howard']; ks = sorted({r['k'] for r in CH if r['k'] >= 2}); sizes = sorted({r['leaves'] for r in CH})
im, d = new()
X = lambda n: x0 + (n - sizes[0]) / (sizes[-1] - sizes[0]) * (x1 - x0)
Yr = lambda v: yb - (v - .9) / .1 * (yb - yt)
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
dashed(d, (x0, Yr(1.0)), (x1, Yr(1.0)), AX)
cols = {2: HI, 3: MID, 4: MID, 6: MID, 8: MID, 12: HI}
for i, k in enumerate(ks):
    rs = sorted((r for r in CH if r['k'] == k), key=lambda r: r['leaves'])
    pts = [(X(r['leaves']), Yr(r['intuitionistic'] / r['classical'])) for r in rs]
    d.line(pts, fill=cols.get(k, MID), width=4 if k not in (2, 12) else 6)
im.save(f'{OUT}/chratio.png')

# Normal-form size of n 2 (log scale) vs n.
EX = [r for r in T['normal_forms'] if r['kind'] == 'exp']
im, d = new()
ns = [r['n'] for r in EX]; mxl = math.log10(max(r['nf_size'] for r in EX) * 1.3)
X = lambda n: x0 + (n - 1) / (ns[-1] - 1) * (x1 - x0); Y = lambda v: yb - math.log10(v) / mxl * (yb - yt)
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
d.line([(X(r['n']), Y(r['term_size'])) for r in EX], fill=MID, width=5)
d.line([(X(r['n']), Y(r['nf_size'])) for r in EX], fill=HI, width=6)
for r in EX: dot(d, (X(r['n']), Y(r['nf_size'])), 7)
im.save(f'{OUT}/nfsize.png')
print('ok')
