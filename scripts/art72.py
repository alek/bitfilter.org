# Figures for article 5.12: python3 scripts/art72.py issues/5/articles/12/images
# Greyscale, no text. Data from scripts/demo72_out.json (scripts/demo72.py); the cover is an original composition.
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo72_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: a field of one hundred cells, ten by ten, most of them empty frames; forty-one are filled, and
# a scatter of points to the right drifts onto a single vertical line, the critical line.
random.seed(72)
im, d = new(8)
solved = set(random.sample(range(100), 41))
s, g, ox, oy = 30, 6, 40, 60
for i in range(100):
    x = ox + (i % 10) * (s + g); y = oy + (i // 10) * (s + g)
    if i in solved: d.rectangle([x, y, x + s, y + s], fill=225)
    else: d.rectangle([x, y, x + s, y + s], outline=90)
lx = 560
for k in range(420):
    y = 40 + random.random() * 400
    t = random.random()
    x = lx + (random.gauss(0, 1) * 90) * (t ** 3)
    r = 1.2 if t < 0.5 else 1.8
    d.ellipse([x - r, y - r, x + r, y + r], fill=int(130 + 110 * (1 - t)))
d.line([lx, 30, lx, 450], fill=200, width=1)
im = im.filter(ImageFilter.GaussianBlur(0.3))
im.save(f'{OUT}/cover.png')

# abc hits: quality q = log c / log rad(abc) against log c, for coprime a + b = c <= 30,000 with q > 1.
im, d = new()
x0, x1, y0, y1 = 60, W - 30, H - 50, 30
lc_min, lc_max = math.log(3), math.log(30000)
q_min, q_max = 1.0, 1.6
def X(c): return x0 + (math.log(c) - lc_min) / (lc_max - lc_min) * (x1 - x0)
def Y(q): return y0 - (q - q_min) / (q_max - q_min) * (y0 - y1)
d.line([x0, y0, x1, y0], fill=AX); d.line([x0, y0, x0, y1], fill=AX)
for q in (1.2, 1.4):
    for xx in range(x0, x1, 8): d.point((xx, Y(q)), fill=DIM)
for c, q in D['abc']['scatter']:
    x, y = X(c), Y(min(q, q_max))
    r = 2.0 if q > 1.2 else 1.3
    d.ellipse([x - r, y - r, x + r, y + r], fill=HI if q > 1.2 else MID)
im.save(f'{OUT}/abc.png')

# Artin: share of primes up to x for which 2 is a primitive root, at x = 10^3 ... 2 x 10^6, with Artin's constant as a dashed line.
im, d = new()
pts = D['artin']; A = D['artin_constant']
x0, x1, y0, y1 = 60, W - 40, H - 50, 40
lo, hi = 0.36, 0.41
def Y2(v): return y0 - (v - lo) / (hi - lo) * (y0 - y1)
lx_min, lx_max = math.log10(pts[0]['x']), math.log10(pts[-1]['x'])
def X2(x): return x0 + (math.log10(x) - lx_min) / (lx_max - lx_min) * (x1 - x0)
d.line([x0, y0, x1, y0], fill=AX); d.line([x0, y0, x0, y1], fill=AX)
for xx in range(x0, x1, 10): d.line([xx, Y2(A), xx + 5, Y2(A)], fill=MID)
prev = None
for p in pts:
    xy = (X2(p['x']), Y2(p['share']))
    if prev: d.line([prev, xy], fill=HI, width=2)
    d.ellipse([xy[0] - 4, xy[1] - 4, xy[0] + 4, xy[1] + 4], fill=HI); prev = xy
im.save(f'{OUT}/artin.png')

# Timeline: one square per resolved problem, stacked by month from May to December 2026; filled squares have a
# Lean-checked proof as well as a written one, outlined squares a written proof only, a dot a Lean proof only.
T = json.load(open(f'{HERE}/demo72_tracker.json'))
months = ['2026-05', '2026-06', '2026-07', '2026-08', '2026-09', '2026-10', '2026-11', '2026-12']
im, d = new()
cw = (W - 80) / len(months); s = 14
d.line([40, H - 40, W - 40, H - 40], fill=AX)
for i, m in enumerate(months):
    items = sorted([p for p in T if p.get('date', '').startswith(m)], key=lambda p: p['level'])
    for j, p in enumerate(items):
        col, row = j % 3, j // 3
        x = 40 + i * cw + 10 + col * (s + 4); y = H - 40 - 6 - (row + 1) * (s + 4)
        if p['level'] == 'both': d.rectangle([x, y, x + s, y + s], fill=HI)
        elif p['level'] == 'written': d.rectangle([x, y, x + s, y + s], outline=MID)
        else: d.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], fill=HI)
im.save(f'{OUT}/timeline.png')
print('ok')
