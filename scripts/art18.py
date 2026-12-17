# Figures for article 18 (limits of search): python3 scripts/art18.py issues/18/images
# Greyscale, no text. Data figures read scripts/search_data.json (search18.py).
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, 'search_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
def dashed(d, p0, p1, c=DIM, step=10):
    (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .35) / n
        d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0), (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)], fill=c, width=4)

# Cover: a grid of cells, mostly dark with some filled; a probe path hops through filled cells and ends at a bright empty one.
random.seed(18); im, d = new()
cols, rows, cs = 24, 15, 28; ox, oy = (W - cols * cs) / 2, (H - rows * cs) / 2
filled = {(i, j) for i in range(cols) for j in range(rows) if random.random() < .72}
for i in range(cols):
    for j in range(rows):
        x, y = ox + i * cs, oy + j * cs
        d.rectangle([x + 3, y + 3, x + cs - 3, y + cs - 3], fill=DIM if (i, j) in filled else BG, outline=DIM - 30)
path = [(2, 2), (9, 5), (4, 11), (15, 3), (20, 9), (12, 13)]
target = next((i, j) for i in range(cols) for j in range(rows) if (i, j) not in filled and i > 16 and j > 9)
path.append(target)
pts = [(ox + i * cs + cs / 2, oy + j * cs + cs / 2) for i, j in path]
d.line(pts, fill=MID, width=5)
for p in pts[:-1]: d.rectangle([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=MID)
x, y = ox + target[0] * cs, oy + target[1] * cs; d.rectangle([x + 2, y + 2, x + cs - 2, y + cs - 2], fill=HI)
im.save(f'{OUT}/cover.png')

# Probes: log-log plot of probes for the final insertions vs 1/delta: uniform (bright line) and funnel (outlined squares,
# dashed line); dashed diagonal reference of slope 1.
rows_ = S['probe']['rows']; im, d = new()
x0, x1, yb, yt = 70, 680, 430, 40
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
xs = lambda inv: x0 + (math.log2(inv) - 1) / 9 * (x1 - x0)
ymax = math.log10(max(max(r['uniform_last'], r['funnel_last']) for r in rows_) * 1.3)
ys = lambda v: yb - (math.log10(v)) / ymax * (yb - yt)
for g in (10, 100, 1000): dashed(d, (x0, ys(g)), (x1, ys(g)), DIM - 20)
U = [(xs(1 / r['delta']), ys(r['uniform_last'])) for r in rows_]
F = [(xs(1 / r['delta']), ys(r['funnel_last'])) for r in rows_]
d.line(U, fill=HI, width=4)
for p in U: d.rectangle([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=HI)
for i in range(len(F) - 1): dashed(d, F[i], F[i + 1], MID, 8)
for p in F: d.rectangle([p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7], outline=MID, width=5)
im.save(f'{OUT}/probes.png')

# Graph search: recall (vertical) vs fraction of points examined (horizontal, log), one line per dataset.
G = S['graph']['curves']; im, d = new()
x0, x1, yb, yt = 70, 680, 430, 40
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
fx = lambda f: x0 + (math.log10(max(f, 1e-3)) + 3) / 3 * (x1 - x0)
ry = lambda r: yb - r * (yb - yt)
for g in (.5, .9, 1): dashed(d, (x0, ry(g)), (x1, ry(g)), DIM - 20)
style = {'low4': (HI, 'fill'), 'iid16': (MID, 'fill'), 'iid128': (MID, 'outline')}
for k, curve in G.items():
    c, st = style.get(k, (MID, 'fill'))
    pts = [(fx(p['frac']), ry(p['recall'])) for p in curve]
    if st == 'fill': d.line(pts, fill=c, width=4)
    else:
        for i in range(len(pts) - 1): dashed(d, pts[i], pts[i + 1], c, 8)
    for p in pts:
        if st == 'fill': d.rectangle([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=c)
        else: d.rectangle([p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6], outline=c, width=5)
im.save(f'{OUT}/graphsearch.png')

# Embedding capacity: largest n per dimension (bright squares) vs Weller et al.'s fitted cubic (outlined squares).
E = [r for r in S['embed']['rows'] if r['max_n']]; im, d = new()
x0, x1, yb, yt = 70, 680, 430, 40
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
fit = lambda dd: -10.5322 + 4.0309 * dd + 0.0520 * dd ** 2 + 0.0037 * dd ** 3
dmax = max(r['d'] for r in E); nmax = max(max(r['max_n'] for r in E), fit(dmax)) * 1.1
px = lambda dd: x0 + (dd / dmax) * (x1 - x0 - 20); py = lambda n: yb - n / nmax * (yb - yt)
for r in E:
    x = px(r['d']); d.rectangle([x - 7, py(fit(r['d'])) - 7, x + 7, py(fit(r['d'])) + 7], outline=MID, width=5)
    d.rectangle([x - 7, py(r['max_n']) - 7, x + 7, py(r['max_n']) + 7], fill=HI)
d.line([(px(dd / 4), py(max(0, fit(dd / 4)))) for dd in range(8, dmax * 4 + 1)], fill=DIM + 20, width=4)
im.save(f'{OUT}/embedcap.png')

# Navigable graph: points in the plane joined by near-neighbour edges, with a greedy path from an entry point to a query.
random.seed(5); im, d = new()
P = [(random.uniform(40, 680), random.uniform(40, 440)) for _ in range(140)]
for i, p in enumerate(P):
    near = sorted(range(len(P)), key=lambda j: (P[j][0] - p[0]) ** 2 + (P[j][1] - p[1]) ** 2)[1:5]
    for j in near: d.line([p, P[j]], fill=DIM - 20, width=3)
q = (600, 380); cur = 0; path = [cur]
dist = lambda i: (P[i][0] - q[0]) ** 2 + (P[i][1] - q[1]) ** 2
while True:
    near = sorted(range(len(P)), key=lambda j: (P[j][0] - P[cur][0]) ** 2 + (P[j][1] - P[cur][1]) ** 2)[1:5]
    nxt = min(near, key=dist)
    if dist(nxt) >= dist(cur): break
    cur = nxt; path.append(cur)
for p in P: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=MID)
d.line([P[i] for i in path], fill=HI, width=4)
d.rectangle([q[0] - 8, q[1] - 8, q[0] + 8, q[1] + 8], outline=HI, width=5)
im.save(f'{OUT}/navigable.png')
print('ok')
