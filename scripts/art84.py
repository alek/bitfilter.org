# Figures for article 6.11: python3 scripts/art84.py issues/6/articles/11/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo84_out.json.
import os, sys, json, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo84_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
K = D['kev']; PY = K['per_year']

# Cover: a grid of small squares, one per KEV entry in listing order (oldest top-left). Most are dim; edge-device
# entries are bright, so they gather into the broken bright band and scattered points the alt text describes.
random.seed(611)
im, d = new(6)
cols = 54; s = W / cols; rows_ = int(H / s)
items = sorted([(y, i) for y in PY for i in range(PY[y]['n'])])
edge_rate = {y: PY[y]['edge'] / PY[y]['n'] for y in PY}
for k, (y, i) in enumerate(items[:cols * rows_]):
    r, c = divmod(k, cols)
    bright = random.random() < edge_rate[y]
    v = 230 if bright else 40 + int(25 * random.random())
    # the left edge band: the network edge
    if c < 3: v = 230 if random.random() < 0.7 else 70
    d.rectangle([c * s + 1, r * s + 1, (c + 1) * s - 2, (r + 1) * s - 2], fill=v)
im.save(f'{OUT}/cover.png')

# Weakness classes by year: stacked columns, memory at the bottom (lightest), then injection, auth, path/file,
# other+unknown (darkest).
order = [('memory', 230), ('injection', 180), ('auth', 135), ('path/file', 95), ('rest', 55)]
im, d = new(0)
years = sorted(PY); maxn = max(PY[y]['n'] for y in years)
bw = (W - 80) / len(years)
for j, y in enumerate(years):
    c = PY[y]['classes']; vals = {'memory': c.get('memory', 0), 'injection': c.get('injection', 0), 'auth': c.get('auth', 0),
        'path/file': c.get('path/file', 0), 'rest': c.get('other', 0) + c.get('unknown', 0)}
    x0 = 40 + j * bw + bw * 0.15; x1 = 40 + (j + 1) * bw - bw * 0.15; ybase = H - 20
    for name, shade in order:
        hgt = vals[name] / maxn * (H - 50)
        d.rectangle([x0, ybase - hgt, x1, ybase], fill=shade); ybase -= hgt
d.line([(30, H - 20), (W - 30, H - 20)], fill=120)
im.save(f'{OUT}/kevclass.png')

# EPSS coverage curve: x = share of CVEs (0-20%), y = share of KEV covered.
E = D['epss']; n = K['count']
im, d = new(0)
X = lambda f: 40 + (W - 70) * f / 0.20; Y = lambda c: H - 25 - (H - 50) * c / n
for g in (0.05, 0.10, 0.15, 0.20): d.line([(X(g), H - 25), (X(g), 20)], fill=35)
for g in (0.25, 0.5, 0.75, 1.0): d.line([(40, Y(g * n)), (W - 30, Y(g * n))], fill=35)
pts = [(X(f), Y(c)) for f, c in E['curve']]
d.line(pts, fill=235, width=4)
d.line([(X(0), Y(0)), (X(0.20), Y(0.20 * n))], fill=110, width=2)   # what random ordering would give
d.line([(40, H - 25), (W - 30, H - 25)], fill=150); d.line([(40, H - 25), (40, 20)], fill=150)
im.save(f'{OUT}/epss.png')
print('figures written to', OUT)

# Publication-to-listing delay: one row per listing year 2022-2026, each KEV entry a dot at its delay on a
# symmetric log scale (left of the bright vertical line: listed before the CVE was published).
import math
im, d = new(0)
def L(x): return math.copysign(math.log10(1 + abs(x)), x)
lo, hi = L(-60), L(4000)
Xl = lambda v: 40 + (W - 70) * (L(max(-60, min(4000, v))) - lo) / (hi - lo)
rr = random.Random(2)
ys = [2022, 2023, 2024, 2025, 2026]
for i, y in enumerate(ys):
    yc = 50 + i * 90
    d.line([(40, yc + 30), (W - 30, yc + 30)], fill=40)
    for yy, lag in K['lag_points']:
        if yy != y: continue
        x = Xl(lag); yj = yc + 30 + rr.uniform(-26, 26)
        d.ellipse([x - 2, yj - 2, x + 2, yj + 2], fill=210)
for v in (7, 30, 365): d.line([(Xl(v), 25), (Xl(v), H - 15)], fill=70)
d.line([(Xl(0), 25), (Xl(0), H - 15)], fill=250, width=2)
im.save(f'{OUT}/lag.png')
