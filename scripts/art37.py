# Figures for article 3.01: python3 scripts/art37.py issues/3/articles/01/images
# Greyscale, no text. Data from scripts/demo37_out.json (the staggered-DiD means are recomputed here
# from the same closed-form design, without noise).
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f'{HERE}/demo37_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def frame(d, x0=60, x1=690, y0=430, y1=40):
    d.line([(x0, y0), (x1, y0)], fill=AX, width=4); d.line([(x0, y0), (x0, y1)], fill=AX, width=4)
def hgrid(d, ys, x0=60, x1=690):
    for y in ys: d.line([(x0 - 10, y), (x0, y)], fill=AX, width=3); dashed(d, (x0 + 5, y), (x1, y), 40, 12, 1)
def dot(d, p, r, c): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def poly(d, pts, c, w=5, dots=True):
    d.line(pts, fill=c, width=w, joint='curve')
    if dots:
        for p in pts: dot(d, p, w + 2, c)
def arrow(d, p0, p1, c, w=5):
    d.line([p0, p1], fill=c, width=w); ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for s in (-0.45, 0.45):
        d.line([p1, (p1[0] - 22 * math.cos(ang + s), p1[1] - 22 * math.sin(ang + s))], fill=c, width=w)

# Cover: a five-node DAG; node X is set by intervention, so its incoming arrows are cut (dashed, dim).
im, d = new()
P = {'A': (170, 110), 'B': (360, 80), 'X': (260, 270), 'M': (470, 260), 'Y': (560, 400)}
def edge(a, b, c=MID, cut=False):
    (x0, y0), (x1, y1) = P[a], P[b]; L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    p0 = (x0 + ux * 42, y0 + uy * 42); p1 = (x1 - ux * 46, y1 - uy * 46)
    if cut: dashed(d, p0, p1, DIM, 14, 4)
    else: arrow(d, p0, p1, c)
edge('A', 'X', cut=True); edge('B', 'X', cut=True); edge('A', 'B'); edge('X', 'M', HI); edge('M', 'Y', HI); edge('B', 'Y')
for k, p in P.items():
    dot(d, p, 34, HI if k == 'X' else MID)
    if k == 'X': d.rectangle([p[0] - 14, p[1] - 14, p[0] + 14, p[1] + 14], fill=BG)
im.save(f'{OUT}/cover.png')

# Staggered adoption: noiseless cohort means, periods 1..10; early cohort (g=3, white) and late (g=8, gray).
im, d = new(); frame(d)
def mean(g, t): return 0.3 * t + (t - g + 1 if t >= g else 0)
fx = lambda t: 60 + (t - 0.5) / 10 * 630; fy = lambda v: 430 - v / 12 * 380
hgrid(d, [fy(v) for v in (3, 6, 9, 12)])
for x in (3, 8): dashed(d, (fx(x - 0.5), 430), (fx(x - 0.5), 40), DIM, 10, 2)
poly(d, [(fx(t), fy(mean(8, t))) for t in range(1, 11)], MID)
poly(d, [(fx(t), fy(mean(3, t))) for t in range(1, 11)], HI)
im.save(f'{OUT}/did.png')

# Synthetic control: treated unit (white) and synthetic control (gray), 40 periods; treatment after 30.
im, d = new(); frame(d)
path = D['synth']['path']; vals = [v for p in path for v in p]; lo, hi = min(vals) - 0.3, max(vals) + 0.3
fx = lambda t: 70 + t / 39 * 610; fy = lambda v: 430 - (v - lo) / (hi - lo) * 380
dashed(d, (fx(29.5), 430), (fx(29.5), 40), AX, 10, 2)
poly(d, [(fx(t), fy(p[1])) for t, p in enumerate(path)], MID, 4, False)
poly(d, [(fx(t), fy(p[0])) for t, p in enumerate(path)], HI, 4, False)
im.save(f'{OUT}/synth.png')

# PPI: coverage bars (0..1) for labels only, predictions only, PPI; dots show mean width (0..0.12).
im, d = new(); frame(d)
pp = D['ppi']; keys = ('classical', 'naive', 'ppi')
fy = lambda c: 430 - c * 380
hgrid(d, [fy(0.95)])
for i, k in enumerate(keys):
    x = 140 + i * 190
    d.rectangle([x, fy(pp[k]['coverage']), x + 90, 430], fill=HI if k == 'ppi' else (DIM if k == 'naive' else MID))
    dot(d, (x + 45, 430 - pp[k]['width'] / 0.12 * 380), 12, HI if k != 'ppi' else 0)
    if k == 'ppi': d.ellipse([x + 33, 430 - pp[k]['width'] / 0.12 * 380 - 12, x + 57, 430 - pp[k]['width'] / 0.12 * 380 + 12], outline=0, width=4)
im.save(f'{OUT}/ppi.png')
print('ok', sorted(os.listdir(OUT)))
