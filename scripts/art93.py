# Figures for article 7.08 (AI in the physical sciences): python3 scripts/art93.py issues/7/articles/08/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo93_out.json and the
# exoplanet table cached by scripts/demo93.py.
import os, sys, json, math, csv, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo93_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: streamlines of uniform flow past five cylinders (the stream function of potential flow, a sum of doublets),
# drawn as level sets of the stream function; inside a horizontal band across the middle the stream function is
# evaluated on a coarse 24-pixel grid and held constant within each cell, as if a cheap surrogate had been patched
# into the simulation. Cylinders are drawn as solid discs.
import numpy as np
C5 = [(170, 150, 34), (330, 300, 46), (470, 130, 28), (590, 330, 38), (250, 400, 22)]
def psi(x, y):
    p = y.astype(float).copy()
    for cx, cy, r in C5:
        dx, dy = x - cx, y - cy; r2 = dx * dx + dy * dy + 1e-9
        p -= r * r * dy / r2
    return p
yy, xx = np.mgrid[0:H, 0:W].astype(float)
P = psi(xx, yy)
band = (yy > 205) & (yy < 265)
cx_, cy_ = (xx // 24) * 24 + 12, (yy // 24) * 24 + 12
P = np.where(band, psi(cx_, cy_), P)
f = np.abs(((P / 14.0) % 1.0) - 0.5)
img = np.where(f > 0.45, 60 + 160 * (f - 0.45) / 0.05, 0).astype(np.uint8)
for cx, cy, r in C5:
    m = (xx - cx) ** 2 + (yy - cy) ** 2 < r * r; img[m] = 0
    ring = np.abs(np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) - r) < 1.2; img[ring] = 235
Image.fromarray(img, 'L').save(f'{OUT}/cover.png')

# Burgers: one out-of-distribution sample. Faint: initial condition; bright line: reference; dots: FNO; gray line:
# 48-point spectral solve. Vertical scale fixed to the sample's range.
S = D['burgers_fno']['sample']; xs = S['x']; n = len(xs)
vals = S['u0'] + S['ref'] + S['fno'] + S['spec48']; lo, hi = min(vals), max(vals)
X = lambda i: 30 + (W - 60) * i / (n - 1); Y = lambda v: H - 30 - (H - 60) * (v - lo) / (hi - lo)
im, d = new(0)
d.line([(30, Y(0)), (W - 30, Y(0))], fill=30)
d.line([(X(i), Y(v)) for i, v in enumerate(S['u0'])], fill=60, width=1)
d.line([(X(i), Y(v)) for i, v in enumerate(S['spec48'])], fill=120, width=2)
d.line([(X(i), Y(v)) for i, v in enumerate(S['ref'])], fill=245, width=2)
for i, v in enumerate(S['fno']): d.ellipse([X(i) - 2.5, Y(v) - 2.5, X(i) + 2.5, Y(v) + 2.5], fill=200)
im.save(f'{OUT}/burgers.png')

# Kepler: log10 P against log10(a^1.5 / M^0.5); brightness by discovery method.
rows = list(csv.DictReader(open(f'{HERE}/demo93_cache/pscomppars.csv')))
pts = []
for r in rows:
    try:
        P, A, M = float(r['pl_orbper']), float(r['pl_orbsmax']), float(r['st_mass'])
        R, T, dd = float(r['st_rad']), float(r['st_teff']), float(r['sy_dist'])
    except: continue
    if min(P, A, M, R, T, dd) <= 0: continue
    pts.append((1.5 * math.log10(A) - 0.5 * math.log10(M), math.log10(P), r['discoverymethod']))
xl, xh = min(p[0] for p in pts), max(p[0] for p in pts); yl, yh = min(p[1] for p in pts), max(p[1] for p in pts)
X = lambda v: 40 + (W - 80) * (v - xl) / (xh - xl); Y = lambda v: H - 40 - (H - 80) * (v - yl) / (yh - yl)
im, d = new(0)
for g in range(-2, 8): 
    if yl <= g <= yh: d.line([(40, Y(g)), (W - 40, Y(g))], fill=22)
shade = {'Transit': 235, 'Radial Velocity': 160}
for x, y, m in sorted(pts, key=lambda p: shade.get(p[2], 90)):
    g = shade.get(m, 90); d.ellipse([X(x) - 1.6, Y(y) - 1.6, X(x) + 1.6, Y(y) + 1.6], fill=g)
c = math.log10(365.25)
d.line([(X(xl), Y(xl + c)), (X(xh), Y(xh + c))], fill=110, width=1)
im.save(f'{OUT}/kepler.png')
print('figures written to', OUT)
