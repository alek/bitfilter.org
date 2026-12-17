# Figures for article 5.07: python3 scripts/art67.py issues/5/articles/07/images
# Grayscale, no text (captions carry the labels). Data from scripts/demo67_out.json (scripts/demo67.py).
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo67_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
def frame(d, x0, y0, x1, y1): d.line([x0, y1, x1, y1], fill=150); d.line([x0, y0, x0, y1], fill=150)

# Cover: a thousand random-walk equity curves in dim gray, all noise; the one that ends highest is drawn
# bright, and after a vertical line (the end of the backtest) it continues as the noise it always was.
random.seed(67)
im, d = new(6)
n, steps, cut = 400, 360, 250
paths = []
for _ in range(n):
    y, p = 0.0, []
    for _ in range(steps): y += random.gauss(0, 1); p.append(y)
    paths.append(p)
best = max(range(n), key=lambda i: paths[i][cut - 1])
sc = H / 2 / (3.2 * math.sqrt(cut))
def pt(i, y): return 20 + (W - 40) * i / (steps - 1), H / 2 - y * sc
for k, p in enumerate(paths):
    if k == best: continue
    d.line([pt(i, y) for i, y in enumerate(p[:cut])], fill=38)
bp = paths[best]
d.line([pt(i, y) for i, y in enumerate(bp[:cut])], fill=245, width=2)
d.line([pt(i, y) for i, y in enumerate(bp[cut - 1:], start=cut - 1)], fill=120, width=2)
xc = pt(cut - 1, 0)[0]
for y in range(10, H - 10, 8): d.line([xc, y, xc, y + 3], fill=170)
im.save(f'{OUT}/cover.png')

# Selection bias: mean best annualized Sharpe ratio among N noise strategies (bright dots, log N axis),
# the 10th-90th percentile range (vertical bars) and the expected-maximum formula (mid-gray curve).
S = D['selection']['rows']
im, d = new()
x0, x1, y0, y1 = 50, W - 30, 30, H - 40
frame(d, x0, y0, x1, y1)
lo, hi = math.log10(1), math.log10(5000)
def X(n): return x0 + 15 + (x1 - x0 - 30) * (math.log10(n) - lo) / (hi - lo)
def Y(v): return y1 - (y1 - y0) * (v + 0.5) / 2.7
for g in [0, 0.5, 1, 1.5, 2]: d.line([x0, Y(g), x1, Y(g)], fill=45)
xs = [r['n'] for r in S]
th = [(X(n), Y(r['theory'])) for n, r in zip(xs, S)]
d.line(th, fill=130, width=2)
for r in S:
    x = X(r['n']); d.line([x, Y(r['best_p10']), x, Y(r['best_p90'])], fill=90, width=3)
    d.ellipse([x - 5, Y(r['best_mean']) - 5, x + 5, Y(r['best_mean']) + 5], fill=245)
im.save(f'{OUT}/selection.png')

# PBO: in-sample Sharpe of the selected strategy (x) against its out-of-sample Sharpe (y), 200 noise
# strategies, every 7th of 12,870 CSCV splits; zero lines mid-gray.
P = D['pbo']['is_oos_noise']
im, d = new()
x0, x1, y0, y1 = 40, W - 30, 20, H - 30
def XP(v): return x0 + (x1 - x0) * (v - 0.5) / 2.3
def YP(v): return y1 - (y1 - y0) * (v + 2.2) / 4.4
d.line([x0, YP(0), x1, YP(0)], fill=110); d.line([XP(1.0), y0, XP(1.0), y1], fill=45)
for a, b in P:
    x, y = XP(a), YP(b); d.ellipse([x - 1.6, y - 1.6, x + 1.6, y + 1.6], fill=215)
im.save(f'{OUT}/pbo.png')

# Almgren-Chriss: shares remaining over one day for increasing risk aversion (brighter = more risk-averse),
# and in the right panel the cost-risk frontier (expected cost x, standard deviation y).
A = D['ac']; rows = A['rows']
im, d = new()
x0, x1, y0, y1 = 30, 420, 30, H - 40
frame(d, x0, y0, x1, y1)
for k, r in enumerate(rows):
    t = r['traj']; m = len(t)
    c = 70 + int(175 * k / (len(rows) - 1))
    d.line([(x0 + (x1 - x0) * i / (m - 1), y1 - (y1 - y0) * v / A['X']) for i, v in enumerate(t)], fill=c, width=2)
fx0, fx1 = 470, W - 20
frame(d, fx0, y0, fx1, y1)
cmax = max(r['cost'] for r in rows); smax = max(r['sd'] for r in rows)
pts = [(fx0 + (fx1 - fx0) * r['cost'] / cmax, y1 - (y1 - y0) * r['sd'] / smax) for r in rows]
d.line(pts, fill=110, width=1)
for k, (x, y) in enumerate(pts):
    c = 70 + int(175 * k / (len(rows) - 1)); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=c)
im.save(f'{OUT}/ac.png')

# Covariance: annualized out-of-sample volatility of minimum-variance portfolios, by estimator (bars in
# caption order) for four sample lengths (groups left to right); a bright line marks the oracle.
C = D['cov']['rows']; keys = ['sample', 'lw_linear', 'lw_nonlinear', 'hrp', 'equal']
im, d = new()
x0, x1, y0, y1 = 30, W - 20, 30, H - 30
vmax = 0.18
def YC(v): return y1 - (y1 - y0) * v / vmax
gw = (x1 - x0) / len(C); bw = gw / (len(keys) + 2)
shades = [200, 150, 245, 110, 70]
for g, r in enumerate(C):
    for k, key in enumerate(keys):
        v = r[key]
        if v is None: continue
        xa = x0 + g * gw + bw * (k + 1)
        d.rectangle([xa, YC(min(v, vmax)), xa + bw * 0.85, y1], fill=shades[k])
d.line([x0, YC(C[0]['oracle']), x1, YC(C[0]['oracle'])], fill=255, width=1)
d.line([x0, y1, x1, y1], fill=150)
im.save(f'{OUT}/cov.png')
print('figures written to', OUT)
