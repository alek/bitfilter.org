# Figures for article 20 (unsolved problems in CS): python3 scripts/art20.py issues/20/images
# Greyscale, no text. Data figures read scripts/cs_data.json (cs20.py); the omega chart uses published bounds.
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(HERE, 'cs_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
def dashed(d, p0, p1, c=AX, step=12, w=4):
    (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .4) / n
        d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0), (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)], fill=c, width=w)

# Cover: a field of dim dots with a few bright ones, joined into a sparse web.
random.seed(20); im, d = new()
pts = [(random.uniform(20, 700), random.uniform(20, 460)) for _ in range(260)]
for p in pts: d.ellipse([p[0] - 2, p[1] - 2, p[0] + 2, p[1] + 2], fill=DIM)
hub = random.sample(pts, 14)
for i, p in enumerate(hub):
    for q in random.sample(hub, 3):
        if q != p: d.line([p, q], fill=MID, width=3)
for p in hub: d.ellipse([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], fill=HI)
im.save(f'{OUT}/cover.png')

# Omega: step plot of upper bounds by year.
OM = [(1969, 2.8074), (1978, 2.795), (1979, 2.7799), (1981, 2.522), (1982, 2.517), (1982.5, 2.496), (1986, 2.479), (1987, 2.375477),
      (2010, 2.3737), (2012, 2.372873), (2014, 2.3728639), (2020, 2.3728596), (2022, 2.371866), (2023, 2.371552), (2024, 2.371339),
      (2026.6, 2.371177), (2026.73, 2.3710549), (2026.75, 2.25)]
im, d = new()
x0, x1, yb, yt = 70, 680, 430, 40
X = lambda y: x0 + (y - 1966) / (2028 - 1966) * (x1 - x0); Y = lambda w: yb - (w - 2) / (3 - 2) * (yb - yt)
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
dashed(d, (x0, Y(2.0) - 4), (x1, Y(2.0) - 4), MID)
dashed(d, (x0, Y(3.0)), (x1, Y(3.0)), AX)
path = [(X(1966), Y(3.0)), (X(1969), Y(3.0))]
for i, (yr, w) in enumerate(OM):
    path.append((X(yr), path[-1][1])); path.append((X(yr), Y(w)))
path.append((X(2028), path[-1][1]))
d.line(path, fill=HI, width=5)
for yr, w in OM: d.rectangle([X(yr) - 6, Y(w) - 6, X(yr) + 6, Y(w) + 6], fill=HI)
im.save(f'{OUT}/omega.png')

# SAT phase: median decisions (log) vs alpha, one line per n (larger n brighter).
S = C['sat']; ns = sorted({r['n'] for r in S})
im, d = new()
x0, x1, yb, yt = 70, 680, 430, 40
X = lambda a: x0 + (a - 3) / 3 * (x1 - x0)
mx = max(r['median_decisions'] for r in S); Y = lambda v: yb - math.log10(max(v, 1)) / math.log10(mx * 1.2) * (yb - yt)
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
dashed(d, (X(4.267), yb), (X(4.267), yt), AX)
for i, n in enumerate(ns):
    rs = sorted((r for r in S if r['n'] == n), key=lambda r: r['alpha'])
    pts = [(X(r['alpha']), Y(r['median_decisions'])) for r in rs]
    c = [MID, MID, HI, HI][i % 4]; w = 3 + i
    d.line(pts, fill=c, width=w)
im.save(f'{OUT}/satphase.png')

# SAT probability: p_sat vs alpha, one line per n.
im, d = new()
Y = lambda p: yb - p * (yb - yt)
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
dashed(d, (X(4.267), yb), (X(4.267), yt), AX)
for i, n in enumerate(ns):
    rs = sorted((r for r in S if r['n'] == n), key=lambda r: r['alpha'])
    d.line([(X(r['alpha']), Y(r['p_sat'])) for r in rs], fill=HI if i == len(ns) - 1 else MID, width=3 + i)
im.save(f'{OUT}/satprob.png')

# BB histogram: number of 3-state machines halting after each step count (log scale bars).
hist = {int(k): v for k, v in next(b for b in C['bb'] if b['states'] == 3)['steps_hist'].items()}
im, d = new()
mx = max(hist.values()); ks = range(1, max(hist) + 1); bw = (x1 - x0) / len(ks)
d.line([(x0, yb), (x1, yb)], fill=AX, width=4)
for i, k in enumerate(ks):
    v = hist.get(k, 0)
    if v: d.rectangle([x0 + i * bw + 4, yb - math.log10(v + 1) / math.log10(mx + 1) * (yb - yt), x0 + (i + 1) * bw - 4, yb], fill=HI if k == max(hist) else MID)
im.save(f'{OUT}/bbhist.png')
print('ok')
