# Figures for article 24 (AI infrastructure): python3 scripts/art24.py issues/24/images
# Greyscale, no text. Simulation figures read scripts/inf_data.json (inf24.py).
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'inf_data.json')))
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
def lx(v, lo, hi): return x0 + (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (x1 - x0)
def ly(v, lo, hi): return yb - (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (yb - yt)

# Cover: racks from above, a grid of cabinets; a few bright (hot / failed).
random.seed(24); im, d = new()
for r in range(7):
    for c in range(12):
        x, y = 40 + c * 55, 40 + r * 60
        d.rectangle([x, y, x + 42, y + 46], outline=200, width=4)
        for k in range(3): d.line([(x + 8, y + 12 + k * 11), (x + 34, y + 12 + k * 11)], fill=190, width=4)
hot = random.sample([(r, c) for r in range(7) for c in range(12)], 7)
for r, c in hot:
    x, y = 40 + c * 55, 40 + r * 60
    d.rectangle([x, y, x + 42, y + 46], fill=HI)
im.save(f'{OUT}/cover.png')

# MTTF vs GPUs (log-log): measured filled, projected open; dashed fit line.
im, d = new(); axes(d)
pts = [(8, 47.7 * 24, True), (1024, 7.9, True), (16384, 1.8, False), (131072, 0.23, False)]
X = lambda g: lx(g, 4, 262144); Y = lambda hh: ly(hh, 0.1, 2000)
dashed(d, (X(8), Y(47.7 * 24)), (X(131072), Y(47.7 * 24 * 8 / 131072)), MID)
for g in [8, 64, 512, 4096, 32768, 262144]: d.line([(X(g), yb), (X(g), yb + 10)], fill=AX, width=4)
for hh in [1, 10, 100, 1000]: dashed(d, (x0, Y(hh)), (x1, Y(hh)), DIM, 18, 2)
for g, hh, meas in pts:
    if meas: dot(d, (X(g), Y(hh)), 11)
    else: ring(d, (X(g), Y(hh)), 12)
im.save(f'{OUT}/mttf.png')

# US data-centre electricity: bars 2014, 2023, 2028 range.
im, d = new(); axes(d)
Yt = lambda v: yb - v / 600 * (yb - yt)
for v in [100, 200, 300, 400, 500]: dashed(d, (x0, Yt(v)), (x1, Yt(v)), DIM, 18, 2)
d.rectangle([150, Yt(58), 250, yb], fill=200)
d.rectangle([330, Yt(176), 430, yb], fill=HI)
d.rectangle([510, Yt(325), 610, yb], fill=HI)
d.rectangle([510, Yt(580), 610, Yt(325)], outline=HI, width=5)
dashed(d, (510, Yt(580)), (610, Yt(325)), HI, 12, 4)
im.save(f'{OUT}/grid.png')

# Energy per query (log): Google narrow, Google full, Altman, Epoch typical, Epoch 10k, Epoch 100k.
im, d = new(); axes(d)
vals = [0.10, 0.24, 0.34, 0.3, 2.5, 40]
Ye = lambda v: ly(v, 0.05, 100)
for v in [0.1, 1, 10, 100]: dashed(d, (x0, Ye(v)), (x1, Ye(v)), DIM, 18, 2)
for i, v in enumerate(vals):
    xc = x0 + 70 + i * 100
    if i < 2: d.rectangle([xc - 30, Ye(v), xc + 30, yb], fill=HI)
    elif i == 2: d.rectangle([xc - 30, Ye(v), xc + 30, yb], outline=HI, width=5)
    else: d.rectangle([xc - 30, Ye(v), xc + 30, yb], fill=200 if i == 3 else HI)
im.save(f'{OUT}/energy.png')

# Goodput vs GPUs: checkpoint 10 s (bright), 60 s (mid), 300 s (dashed), restart 300 s; restart 1800 s with 60 s ckpt as dotted thin.
A = D['A']; gpus = sorted({r['gpus'] for r in A})
im, d = new(); axes(d)
Xg = lambda g: lx(g, 700, 380000); Yg = lambda v: yb - v * (yb - yt)
for v in [0.25, 0.5, 0.75, 1.0]: dashed(d, (x0, Yg(v)), (x1, Yg(v)), DIM, 18, 2)
def series(ck, rs): return [(Xg(g), Yg(next(r['goodput'] for r in A if r['gpus'] == g and r['ckpt_s'] == ck and r['restart_s'] == rs))) for g in gpus]
poly(d, series(10, 300), HI, 6); [dot(d, p, 7) for p in series(10, 300)]
poly(d, series(300, 300), HI, 5, dash=True)
poly(d, series(60, 300), 200, 5); [sq(d, p, 6, 200) for p in series(60, 300)]
poly(d, series(60, 1800), 200, 4, dash=True); [ring(d, p, 8, 200) for p in series(60, 1800)]
im.save(f'{OUT}/goodput.png')

# Serving: p99 time to first token (log, 0.05..300 s) vs request rate for four policies.
B = D['B']; pols = ['static', 'reserve', 'paged', 'paged+chunked']
rates = sorted({r['rate'] for r in B})
im, d = new(); axes(d)
Xr = lambda v: x0 + 20 + (v - min(rates)) / (max(rates) - min(rates)) * (x1 - x0 - 40)
Yr = lambda v: ly(max(min(v, 300), 0.05), 0.05, 300)
for v in [0.1, 1, 10, 100]: dashed(d, (x0, Yr(v)), (x1, Yr(v)), DIM, 18, 2)
styles = {'static': (150, False, 'sq'), 'reserve': (200, True, 'ring'), 'paged': (HI, False, 'dot'), 'paged+chunked': (HI, True, 'dot')}
for p in pols:
    c, dash, mk = styles[p]
    pts = [(Xr(r['rate']), Yr(r['ttft_p99'] if r['ttft_p99'] is not None else 300)) for r in B if r['policy'] == p]
    poly(d, pts, c, 5, dash)
    for q in pts:
        (sq if mk == 'sq' else ring if mk == 'ring' else dot)(d, q, 7 if mk != 'ring' else 9, c)
im.save(f'{OUT}/serving.png')
print('figures written')
