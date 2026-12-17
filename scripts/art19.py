# Figures for article 19 (open problems in time series): python3 scripts/art19.py issues/19/images
# Greyscale, no text. Data figures read scripts/ts_data.json (ts19.py).
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, 'ts_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
def dashed(d, p0, p1, c=AX, step=12, w=4):
    (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .4) / n
        d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0), (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)], fill=c, width=w)

# Cover: a single wavy line from the left that splits into a fan of diverging paths on the right.
random.seed(19); im, d = new()
pts = [(x, 240 + 40 * math.sin(x / 45)) for x in range(20, 330, 3)]
d.line(pts, fill=HI, width=5)
for k in range(14):
    y0 = pts[-1][1]; path = [pts[-1]]; v = random.gauss(0, 1)
    for x in range(330, 710, 4):
        v += random.gauss(0, .35); y0 += v * (x - 320) / 120; path.append((x, max(10, min(470, y0))))
    d.line(path, fill=MID if k % 3 else HI, width=3)
im.save(f'{OUT}/cover.png')

# Exponent: years on x (1998 to 2026), exponent on y (0.5 to 0.7). Upper bound (bright line), lower bound (outlined squares), open band shaded.
im, d = new()
x0, x1, yb, yt = 70, 680, 430, 50
X = lambda yr: x0 + (yr - 1996) / (2027 - 1996) * (x1 - x0); Y = lambda e: yb - (e - .48) / (.70 - .48) * (yb - yt)
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
up = [(1998, 2 / 3), (2024, 2 / 3 - .002), (2026.8, .662942)]
lo = [(1998, .5), (2021, .528), (2024, .54389), (2026.8, .54389)]
poly = [(X(a), Y(b)) for a, b in [(1998, 2 / 3), (2024, 2 / 3), (2024, .6645), (2026.8, .662942)]] + [(X(a), Y(b)) for a, b in reversed(lo)]
d.polygon(poly, fill=DIM - 25)
d.line([(X(1998), Y(2 / 3)), (X(2024), Y(2 / 3)), (X(2024), Y(.6645)), (X(2026.8), Y(.662942))], fill=HI, width=6)
d.line([(X(1998), Y(.5)), (X(2021), Y(.5)), (X(2021), Y(.528)), (X(2024), Y(.528)), (X(2024), Y(.54389)), (X(2026.8), Y(.54389))], fill=MID, width=6)
for a, b in [(2021, .528), (2024, .54389)]: d.rectangle([X(a) - 9, Y(b) - 9, X(a) + 9, Y(b) + 9], outline=HI, width=4)
for a, b in [(2024, .6645), (2026.8, .662942)]: d.rectangle([X(a) - 9, Y(b) - 9, X(a) + 9, Y(b) + 9], fill=HI)
im.save(f'{OUT}/exponent.png')

# Lyapunov: a bundle of trajectories from one point fanning out: base curve plus offsets growing exponentially.
random.seed(4); im, d = new()
for k in range(12):
    e = (k - 5.5) / 5.5; path = []
    for i in range(165):
        x = 30 + i * 4; off = e * 1.2 * math.exp(i / 30); y = 240 + 70 * math.sin(i / 16 + e * 0.002 * math.exp(i / 30)) + off
        if 15 < y < 465: path.append((x, y))
        else: break
    if len(path) > 1: d.line(path, fill=HI if k in (0, 11) else MID, width=4)
im.save(f'{OUT}/lyapunov.png')

# AR context: error ratio (log) vs context length (log). Least squares (bright, filled squares), Chronos models (outlined), optimum dashed.
A = T['ar']; im, d = new()
x0, x1, yb, yt = 70, 680, 430, 50
ns = A['n']; X = lambda n: x0 + (math.log2(n) - math.log2(ns[0])) / (math.log2(ns[-1]) - math.log2(ns[0])) * (x1 - x0)
mx = max(r['mse'][k][0] / r['mse']['Oracle'][0] for r in A['rows'] for k in r['mse'] if k.startswith('Chronos') or k.startswith('Least')) * 1.15
Y = lambda v: yb - math.log(v) / math.log(mx) * (yb - yt)
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
dashed(d, (x0, Y(1.0) - 3), (x1, Y(1.0) - 3), MID)
for k in A['rows'][0]['mse']:
    if k in ('Oracle', 'Last value'): continue
    pts = [(X(r['n']), Y(r['mse'][k][0] / r['mse']['Oracle'][0])) for r in A['rows']]
    if k.startswith('Least'):
        d.line(pts, fill=HI, width=5)
        for p in pts: d.rectangle([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], fill=HI)
    else:
        d.line(pts, fill=MID, width=4)
        for p in pts: d.rectangle([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], outline=HI, width=4)
im.save(f'{OUT}/arcontext.png')

# Lorenz: normalised error vs horizon, one line per method; parroting bright, Chronos outlined/dotted, AR mid.
L = T['lorenz']; im, d = new()
x0, x1, yb, yt = 70, 680, 430, 50; hz = L['horizon']
X = lambda i: x0 + i / (hz - 1) * (x1 - x0); top = 1.5; Y = lambda v: yb - min(v, top) / top * (yb - yt)
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
dashed(d, (x0, Y(1)), (x1, Y(1)), AX)
for k, v in L['nrmse'].items():
    if k == 'Context mean': continue
    pts = [(X(i), Y(e)) for i, e in enumerate(v)]
    if k == 'Context parroting': d.line(pts, fill=HI, width=6)
    elif k.startswith('Chronos'):
        for i in range(0, len(pts) - 1, 2): d.line([pts[i], pts[i + 1]], fill=HI, width=4)
    else: d.line(pts, fill=MID, width=3)
im.save(f'{OUT}/lorenz.png')
print('ok')
