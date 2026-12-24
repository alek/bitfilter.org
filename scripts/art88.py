# Figures for article 7.03: python3 scripts/art88.py issues/7/articles/03/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo88_out.json and, for the
# timeline, the list FATES below (year each conjecture or hypothesis was posed, year of resolution, outcome).
import os, sys, json, math, statistics as st
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo88_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: Huang's signed matrix A_7 (128 x 128), +1 bright, -1 mid gray, 0 black, drawn as a grid of cells centered
# on the canvas, with the 2^(n-1)+1 = 65 rows and columns of one induced subgraph outlined by a frame.
def huang(n):
    A = [[0]]
    for _ in range(n):
        m = len(A); B = [[0] * (2 * m) for _ in range(2 * m)]
        for i in range(m):
            for j in range(m):
                B[i][j] = A[i][j]; B[m + i][m + j] = -A[i][j]
            B[i][m + i] = 1; B[m + i][i] = 1
        A = B
    return A
A = huang(7); m = len(A)
im, d = new(0)
s = 3; x0 = (W - m * s) // 2; y0 = (H - m * s) // 2
for i in range(m):
    for j in range(m):
        v = A[i][j]
        if v: d.rectangle([x0 + j * s, y0 + i * s, x0 + j * s + s - 2, y0 + i * s + s - 2], fill=250 if v > 0 else 120)
k = m // 2 + 1
d.rectangle([x0 - 4, y0 - 4, x0 + k * s + 2, y0 + k * s + 2], outline=180)
im.save(f'{OUT}/cover.png')

# Pigeonhole: conflicts (log scale) against the number of holes, CaDiCaL bright and MiniSat dim; runs that hit the
# conflict budget are drawn as hollow squares at the budget line; the symmetry-broken runs (0 or 1 conflict) are the
# row of small dots at the bottom.
P = D['php']; ns = sorted({r['n'] for r in P}); BUD = 3_000_000
lo, hi = 0, math.log10(BUD * 1.5)
X = lambda n: 70 + (W - 120) * (n - ns[0]) / (ns[-1] - ns[0])
Y = lambda c: H - 50 - (H - 100) * (math.log10(max(c, 1)) - lo) / (hi - lo)
im, d = new(0)
for e in range(0, 7):
    y = Y(10 ** e); d.line([(50, y), (W - 30, y)], fill=30)
d.line([(50, Y(BUD)), (W - 30, Y(BUD))], fill=90)
for solver, shade in (('CaDiCaL 1.5.3', 245), ('MiniSat 2.2', 140)):
    pts = []
    for n in ns:
        r = [x for x in P if x['n'] == n and x['solver'] == solver and not x['symmetry']][0]
        x, y = X(n) + (-5 if shade == 245 else 5), Y(r['conflicts'])
        if r['result'] is False:
            pts.append((x, y)); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=shade)
        else:
            d.rectangle([x - 5, y - 5, x + 5, y + 5], outline=shade, width=2)
    if len(pts) > 1: d.line(pts, fill=shade, width=2)
    for n in ns:
        r = [x for x in P if x['n'] == n and x['solver'] == solver and x['symmetry']][0]
        x = X(n) + (-5 if shade == 245 else 5); y = Y(max(r['conflicts'], 1))
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=shade)
im.save(f'{OUT}/php.png')

# Tseitin: median conflicts (log scale) against vertices for CaDiCaL (bright) and MiniSat (dim), each of the three
# graphs a small dot; the flat line along the bottom is Gaussian elimination's time in microseconds on the same
# log scale (shown as a dashed run of short dashes).
T = D['tseitin']; nv = sorted({r['vertices'] for r in T})
X = lambda v: 70 + (W - 120) * (v - nv[0]) / (nv[-1] - nv[0])
hi = math.log10(max(r['conflicts'] for r in T) * 2)
Y = lambda c: H - 50 - (H - 100) * math.log10(max(c, 1)) / hi
im, d = new(0)
for e in range(0, int(hi) + 1):
    y = Y(10 ** e); d.line([(50, y), (W - 30, y)], fill=30)
for solver, shade in (('CaDiCaL 1.5.3', 245), ('MiniSat 2.2', 140)):
    med = []
    for v in nv:
        xs = [r['conflicts'] for r in T if r['vertices'] == v and r['solver'] == solver]
        for c in xs: d.ellipse([X(v) - 2, Y(c) - 2, X(v) + 2, Y(c) + 2], fill=shade)
        med.append((X(v), Y(st.median(xs))))
    d.line(med, fill=shade, width=3)
g = [(X(v), Y(max(r['gauss_seconds'] for r in T if r['vertices'] == v) * 1e6)) for v in nv]
for (a, b), (c, e) in zip(g, g[1:]):
    for t in range(0, 10, 3):
        d.line([(a + (c - a) * t / 10, b + (e - b) * t / 10), (a + (c - a) * (t + 1.5) / 10, b + (e - b) * (t + 1.5) / 10)], fill=200, width=2)
im.save(f'{OUT}/tseitin.png')

# Fates: one row per conjecture or hypothesis, from the year it was posed (left edge 1955) to its resolution or to
# 2026; bright = proved (or claimed proved), mid = refuted (or claimed refuted), dim = still open. A short tick at the
# right end marks 2026 resolutions.
sys.path.insert(0, HERE); from gen88_fates import FATES  # (name, posed, resolved, outcome)
t0, t1 = 1955, 2027
X = lambda y: 30 + (W - 60) * (y - t0) / (t1 - t0)
im, d = new(0)
for y in range(1960, 2030, 10):
    d.line([(X(y), 8), (X(y), H - 8)], fill=26)
rh = (H - 24) / len(FATES)
shade = {'proved': 245, 'refuted': 150, 'open': 60}
for j, (nm, a0, a1, out) in enumerate(FATES):
    y = 12 + j * rh
    d.rectangle([X(a0), y + 2, X(a1 or 2026.9), y + rh - 3], fill=shade[out])
    if a1 == 2026: d.rectangle([X(2026.9) + 3, y + 2, X(2026.9) + 6, y + rh - 3], fill=255)
im.save(f'{OUT}/fates.png')
print('figures written to', OUT)
