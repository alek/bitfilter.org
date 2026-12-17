# Figures for article 27 (multiphysics): python3 scripts/art27.py issues/2/articles/03/images
# Greyscale, no text. Experiment figures read scripts/mp_data.json (mp27.py).
import json, os, sys, math
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'mp_data.json')))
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
def ring(d, p, r=10, c=HI): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], outline=c, width=4)
def sq(d, p, r=8, c=HI): d.rectangle([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def lx(v, lo, hi): return x0 + 20 + (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (x1 - x0 - 40)
def ly(v, lo, hi): return yb - (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (yb - yt)

# Cover: coarse mesh on the left, fine mesh on the right, curved interface, exchange arrows.
im, d = new()
cx = lambda y: 360 + 50 * math.sin(y / 480 * math.pi * 2)
for y in range(40, 441, 80):
    d.line([(40, y), (cx(y) - 6, y)], fill=200, width=4)
for x in range(40, 330, 80):
    d.line([(x, 40), (x, 440)], fill=200, width=4)
for y in range(40, 441, 32):
    d.line([(cx(y) + 6, y), (690, y)], fill=200, width=4)
for x in range(430, 691, 32):
    d.line([(x, 40), (x, 440)], fill=200, width=4)
pts = [(cx(y), y) for y in range(30, 451, 5)]
d.rectangle([0, 0, 0, 0], fill=0)
for y in range(30, 451):
    d.line([(cx(y) - 18, y), (cx(y) + 18, y)], fill=0, width=1)
poly(d, pts, HI, 8)
for y in [120, 240, 360]:
    c = cx(y)
    d.line([(c - 70, y - 14), (c - 20, y - 14)], fill=HI, width=5); d.polygon([(c - 20, y - 24), (c - 4, y - 14), (c - 20, y - 4)], fill=HI)
    d.line([(c + 70, y + 14), (c + 20, y + 14)], fill=HI, width=5); d.polygon([(c + 20, y + 4), (c + 4, y + 14), (c + 20, y + 24)], fill=HI)
im.save(f'{OUT}/cover.png')

# Coupling iterations vs density ratio.
A = D['A']; ratios = sorted({r['ratio'] for r in A})
im, d = new(); axes(d)
X = lambda r: lx(r, 0.007, 140); Y = lambda v: yb - v / 30 * (yb - yt)
for m, mk, dash in [('plain', 'sq', False), ('relaxed', 'ring', True), ('aitken', 'dot', False), ('iqn', 'dot', True)]:
    rows = [r for r in A if r['method'] == m]
    ok = [(X(r['ratio']), Y(r['mean_iters'])) for r in rows if not r['diverged']]
    poly(d, ok, HI, 5, dash)
    for p in ok: (sq if mk == 'sq' else ring if mk == 'ring' else dot)(d, p, 7 if mk != 'ring' else 9)
    div = [r for r in rows if r['diverged']]
    if div:  # an X at the first diverging ratio, at the top
        p = (X(div[0]['ratio']), Y(29)); s = 12
        d.line([(p[0] - s, p[1] - s), (p[0] + s, p[1] + s)], fill=HI, width=5); d.line([(p[0] - s, p[1] + s), (p[0] + s, p[1] - s)], fill=HI, width=5)
im.save(f'{OUT}/coupling.png')

# Splitting error vs dt, log-log.
B = D['B']
im, d = new(); axes(d)
Xd = lambda dt: lx(dt, 1 / 400, 0.4); Yd = lambda e: ly(e, 1e-7, 1e-1)
for k, dash in [('lie', False), ('strang', True)]:
    pts = [(Xd(r['dt']), Yd(r['max_err'])) for r in B if r['kind'] == k]
    poly(d, pts, HI, 5, dash)
    for p in pts: dot(d, p, 8)
im.save(f'{OUT}/splitting.png')

# Rollout error vs steps, log-log.
C = D['C']['rollout']
im, d = new(); axes(d)
Xs = lambda s: lx(s, 0.8, 330); Ys = lambda e: ly(e, 1e-4, 1)
pts = [(Xs(r['steps']), Ys(r['max_err'])) for r in C]
poly(d, pts, HI, 5)
for p in pts: dot(d, p, 9)
im.save(f'{OUT}/rollout.png')
print('figures written')
