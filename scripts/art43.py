# Figures for article 3.07: python3 scripts/art43.py issues/3/articles/07/images
# Greyscale, no text. Data from scripts/demo43_out.json.
import os, sys, math, json
import numpy as np
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo43_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def frame(d): d.line([(60, 430), (690, 430)], fill=AX, width=4); d.line([(60, 430), (60, 40)], fill=AX, width=4)
def hgrid(d, ys):
    for y in ys: d.line([(50, y), (60, y)], fill=AX, width=3); dashed(d, (65, y), (690, y), 40, 12, 1)
def dot(d, p, r, c): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def poly(d, pts, c, w=5, dots=True):
    d.line(pts, fill=c, width=w, joint='curve')
    if dots:
        for p in pts: dot(d, p, w + 2, c)

# Cover: nested regions (circuit classes) with a staircase of chain-of-thought steps climbing out of them.
im, d = new()
for k, (w, h, c) in enumerate(((620, 400, 40), (470, 300, 70), (330, 210, 110), (200, 130, 160))):
    d.rounded_rectangle([60, 440 - h, 60 + w, 440], radius=18, outline=c, width=5)
x, y = 150, 400
for s in range(13):
    nx, ny = x + 40, y - 28
    d.line([(x, y), (nx, y), (nx, ny)], fill=HI, width=6); x, y = nx, ny
dot(d, (x, y), 10, HI)
im.save(f'{OUT}/cover.png')

# The class ladder: nested boxes AC0 (innermost), TC0, NC1, P (outer). Dots: constant-precision transformer (AC0),
# log-precision transformer (TC0), log-depth transformer (graph connectivity: outside NC1 unless NC1 = NL), poly-length CoT (P).
im, d = new()
boxes = [(60, 40, 690, 440), (110, 150, 440, 405), (130, 205, 340, 390), (150, 260, 250, 375)]
for i, b in enumerate(boxes): d.rounded_rectangle(b, radius=16, outline=[DIM, MID - 20, MID, HI][i], width=4)
for p, c in (((200, 320), MID), ((295, 300), HI), ((540, 250), HI), ((630, 90), HI)): dot(d, p, 11, c)
im.save(f'{OUT}/classes.png')

# Learning parity vs majority with a fixed budget: test accuracy against input length (4..24 bits).
im, d = new(); frame(d)
rows = D['learn']['rows']; ks = sorted(rows, key=int)
fx = lambda nb: 90 + (int(nb) - 4) / 20 * 570; fy = lambda a: 430 - (a - 0.4) / 0.6 * 380
hgrid(d, [fy(v) for v in (0.5, 0.75, 1.0)])
dashed(d, (60, fy(0.5)), (690, fy(0.5)), DIM + 40, 12, 3)
poly(d, [(fx(k), fy(rows[k]['majority'])) for k in ks], MID, 4)
poly(d, [(fx(k), fy(rows[k]['parity'])) for k in ks], HI, 6)
im.save(f'{OUT}/parity.png')

# Good-Turing: singleton ("monofact") rate vs calibrated hallucination rate across corpus sizes (log x).
im, d = new(); frame(d)
G = D['goodturing']; fx = lambda M: 90 + (math.log10(M) - math.log10(2e4)) / (math.log10(2.5e6) - math.log10(2e4)) * 570
fy = lambda v: 430 - v / 0.25 * 380
hgrid(d, [fy(v) for v in (0.05, 0.1, 0.15, 0.2, 0.25)])
for i in range(len(G) - 1): dashed(d, (fx(G[i]['M']), fy(G[i]['monofact'])), (fx(G[i + 1]['M']), fy(G[i + 1]['monofact'])), MID, 12, 4)
for g in G: dot(d, (fx(g['M']), fy(g['monofact'])), 12, MID)
poly(d, [(fx(g['M']), fy(g['hallucination'])) for g in G], HI, 3)
im.save(f'{OUT}/goodturing.png')

# Scaling-law extrapolation: observed points (1e7..1e9), true curve to 1e12 (dashed), bootstrap fits (gray fan).
im, d = new(); frame(d)
S = D['scaling']; fx = lambda N: 70 + (math.log10(N) - 7) / 5 * 610; fy = lambda L: 430 - (L - 1.5) / 1.6 * 380
hgrid(d, [fy(v) for v in (1.6, 2.0, 2.4, 2.8)])
rng = np.random.default_rng(3); E0, A0, a0 = S['true']['E'], S['true']['A'], S['true']['alpha']
for k in range(40):
    a = rng.uniform(*S['alpha_ci']); E = rng.uniform(*S['E_ci'])
    A = math.exp(np.mean([math.log(max(1e-9, L - E)) + a * math.log(N) for N, L in zip(S['Ns'], S['Lobs'])]))
    pts = [(fx(N), fy(E + A * N ** -a)) for N in np.logspace(7, 12, 40)]
    d.line(pts, fill=DIM, width=1)
pts = [(fx(N), fy(E0 + A0 * N ** -a0)) for N in np.logspace(7, 12, 60)]
for i in range(len(pts) - 1): dashed(d, pts[i], pts[i + 1], HI, 8, 3)
for N, L in zip(S['Ns'], S['Lobs']): dot(d, (fx(N), fy(L)), 7, HI)
d.line([(fx(1e9), 40), (fx(1e9), 430)], fill=MID, width=2)
im.save(f'{OUT}/scaling.png')

# Model collapse: median fitted standard deviation over 300 generations (sampled every 10). Bright: accumulate; mid: replace.
im, d = new(); frame(d)
C = D['collapse']; n = len(C['replace_sd']); fx = lambda i: 70 + i / (n - 1) * 610; fy = lambda s: 430 - s / 1.05 * 380
hgrid(d, [fy(v) for v in (0.25, 0.5, 0.75, 1.0)])
poly(d, [(fx(i), fy(s)) for i, s in enumerate(C['accumulate_sd'])], HI, 4, False)
poly(d, [(fx(i), fy(s)) for i, s in enumerate(C['replace_sd'])], MID, 4, False)
im.save(f'{OUT}/collapse.png')
print('ok', sorted(os.listdir(OUT)))
