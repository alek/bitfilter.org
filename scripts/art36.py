# Figures for article 2.12: python3 scripts/art36.py issues/2/articles/12/images
# Greyscale, no text. Data from scripts/demo36_out.json.
import os, sys, math, json
import numpy as np
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f'{HERE}/demo36_out.json'))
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

# Cover: a rough path (fractional noise, H = 0.1) above a smooth Brownian-like path.
im, d = new(); rng = np.random.default_rng(9)
def fgn(n, H):
    k = np.arange(n + 1); g = 0.5 * ((k + 1.0) ** (2 * H) - 2 * k ** (2 * H) + np.abs(k - 1.0) ** (2 * H))
    c = np.concatenate([g, g[-2:0:-1]]); lam = np.fft.fft(c).real; lam[lam < 0] = 0; m = len(c)
    z = rng.normal(size=m) + 1j * rng.normal(size=m); return (np.fft.fft(np.sqrt(lam / m) * z).real)[:n]
for H_, y0, c in ((0.1, 140, HI), (0.5, 350, MID)):
    x = np.cumsum(fgn(660, H_)); x = (x - x.mean()) / np.abs(x - x.mean()).max()
    d.line([(30 + i, y0 - 95 * v) for i, v in enumerate(x)], fill=c, width=3)
im.save(f'{OUT}/cover.png')

# Roughness: log m(2, lag) against log lag for three series, each shifted to start at the same point.
im, d = new(); frame(d)
R = D['rough']; keys = list(R)
fx = lambda l: 60 + math.log(l) / math.log(10) * 620
allm = [v - R[k]['logm'][0] for k in keys for v in R[k]['logm']]
lo, hi = min(allm), max(allm)
fy = lambda v: 430 - (v - lo) / (hi - lo) * 360 - 20
hgrid(d, [fy(lo + (hi - lo) * t) for t in (0.33, 0.66, 1.0)])
for k, c in zip(keys, (HI, MID, DIM + 60)):
    m0 = R[k]['logm'][0]; poly(d, [(fx(l), fy(v - m0)) for l, v in zip(range(1, 11), R[k]['logm'])], c, 4)
im.save(f'{OUT}/rough.png')

# Hedging P&L histograms on test paths, -8 .. 4 per option sold. Dim: no hedge; mid: daily delta; bright: banded.
im, d = new(); frame(d)
T = D['hedge']['test']; labs = list(T)
mx = max(max(T[l]['hist']) for l in labs[1:])
for l, c, w in zip(labs, (DIM, MID, HI), (3, 4, 4)):
    h = T[l]['hist']; pts = [(60 + (i + 0.5) / 60 * 630, 430 - min(v / mx, 1.05) * 370) for i, v in enumerate(h)]
    d.line(pts, fill=c, width=w)
x0 = 60 + 8 / 12 * 630; dashed(d, (x0, 430), (x0, 40), AX, 12, 2)
im.save(f'{OUT}/hedge.png')

# Hawkes: intensity over the first 120 seconds (bright line), events as ticks along the bottom.
im, d = new(); frame(d)
lp = D['hawkes']['lam_path']; top = max(lp) * 1.05
fy = lambda v: 400 - v / top * 340
hgrid(d, [fy(v) for v in (1, 2.5, 5) if v < top])
d.line([(60 + i / len(lp) * 630, fy(v)) for i, v in enumerate(lp)], fill=HI, width=3)
dashed(d, (60, fy(D['hawkes']['expected_rate'])), (690, fy(D['hawkes']['expected_rate'])), MID, 14, 3)
for t in D['hawkes']['events_120']: x = 60 + t / 120 * 630; d.line([(x, 410), (x, 428)], fill=MID, width=2)
im.save(f'{OUT}/hawkes.png')

# Factor zoo: histogram of t-statistics, -5 .. 8. Dim bars: 1,900 null factors; bright: 100 true.
im, d = new(); frame(d)
hn, ht = D['zoo']['hist_null'], D['zoo']['hist_true']; mx = max(hn)
bw = 630 / 40
for i, (a, b) in enumerate(zip(hn, ht)):
    x = 60 + i * bw
    d.rectangle([x + 2, 430 - a / mx * 370, x + bw - 2, 430], fill=DIM)
    if b: d.rectangle([x + 4, 430 - (a + b) / mx * 370, x + bw - 4, 430 - a / mx * 370], fill=HI)
for t, c in ((1.96, MID), (3.0, HI)):
    x = 60 + (t + 5) / 13 * 630; dashed(d, (x, 430), (x, 40), c, 12, 3)
    x = 60 + (-t + 5) / 13 * 630; dashed(d, (x, 430), (x, 40), c, 12, 3)
im.save(f'{OUT}/zoo.png')

# Complexity: out-of-sample R^2 (top, clipped at -2) and Sharpe ratio (bottom) against P/T, log x.
im, d = new()
C = D['complexity']; fx = lambda c: 60 + (math.log10(c) + 2) / 4.1 * 630
d.line([(60, 220), (690, 220)], fill=AX, width=3); d.line([(60, 430), (690, 430)], fill=AX, width=3)
d.line([(60, 40), (60, 430)], fill=AX, width=4)
x1 = fx(1.0); dashed(d, (x1, 40), (x1, 430), AX, 12, 2)
for k, c in (('0.001', MID), ('1.0', HI)):
    pts = [(fx(r['c']), 60 + min(-r['r2'], 2) / 2 * 150) for r in C[k]]; poly(d, pts, c, 3)
    pts = [(fx(r['c']), 330 - r['sharpe'] / 0.2 * 90) for r in C[k]]; poly(d, pts, c, 3)
dashed(d, (60, 330), (690, 330), DIM + 40, 10, 2)
im.save(f'{OUT}/complexity.png')

# LVR: cumulative loss over 30 days as a fraction of pool value for 8 paths (mid), theory line (bright dashed).
im, d = new(); frame(d)
L = D['lvr']; top = L['theory_30d'] * 1.15
fy = lambda v: 430 - v / top * 380
hgrid(d, [fy(top * t) for t in (0.25, 0.5, 0.75)])
for cu in L['curves']:
    d.line([(60 + i / 30 * 630, fy(v)) for i, v in enumerate(cu)], fill=MID, width=2)
dashed(d, (60, 430), (690, fy(L['theory_30d'])), HI, 14, 4)
im.save(f'{OUT}/lvr.png')
print('ok', sorted(os.listdir(OUT)))
