# Figures for article 7.07 (GPU security): python3 scripts/art92.py issues/7/articles/07/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo92_out.json.
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo92_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: 24 warps of 32 lanes (rows of cells). Every lane carries a filled cell, its data; the thin frame around a
# cell, its bounds, is drawn only for the lanes that the article's prototypes would check (a deterministic pseudo-
# random 1 in 5), and the small mark to the right of each row, a return address with no shadow copy, is hollow.
im, d = new(0)
rnd = random.Random(707)
rows, lanes = 24, 32; c = 15; gx = (W - lanes * c - 40) // 2; gy = (H - rows * c) // 2
for r in range(rows):
    for l in range(lanes):
        x, y = gx + l * c, gy + r * c
        g = 60 + int(150 * (0.5 + 0.5 * math.sin((r * 0.37 + l * 0.21)))) if rnd.random() > 0.08 else 245
        d.rectangle([x + 3, y + 3, x + c - 4, y + c - 4], fill=g)
        if rnd.random() < 0.2: d.rectangle([x + 1, y + 1, x + c - 2, y + c - 2], outline=230)
    xr = gx + lanes * c + 14
    d.rectangle([xr, gy + r * c + 3, xr + 8, gy + r * c + c - 4], outline=200)
im.save(f'{OUT}/cover.png')

# KEV timeline: one dot per GPU-stack entry of CISA's catalog, horizontal position the date it was added (November
# 2021 to December 2026), one row per layer (top to bottom in the order of LAYER_ORDER); dot brightness by weakness:
# brightest use after free, then out of bounds, then the rest.
LAYER_ORDER = ['Mobile GPU kernel drivers', 'Apple display and surface drivers', 'Browser GPU and graphics stack',
               'Windows graphics kernel and compositor', 'Virtualized GPU (Hyper-V RemoteFX)', 'GPU cluster management software',
               'GPU vendor utility drivers']
import datetime as dt
t0, t1 = dt.date(2021, 10, 1), dt.date(2027, 1, 31)
X = lambda s: 40 + (W - 80) * ((dt.date.fromisoformat(s) - t0).days / (t1 - t0).days)
im, d = new(0)
for yr in range(2022, 2027):
    xx = X(f'{yr}-01-01'); d.line([(xx, 30), (xx, H - 30)], fill=26)
rowh = (H - 80) / len(LAYER_ORDER)
for i, lay in enumerate(LAYER_ORDER):
    y = 40 + rowh * (i + 0.5); d.line([(40, y), (W - 40, y)], fill=18)
    pts = sorted([r for r in D['kev']['rows'] if r['layer'] == lay], key=lambda r: r['added'])
    seen = {}
    for r in pts:
        k = r['added']; seen[k] = seen.get(k, 0) + 1
        g = 250 if r['weakness'] == 'use after free' else 190 if r['weakness'] == 'out of bounds' else 120
        x = X(k); yy = y + (seen[k] - 1) * 9 - 10 * (seen[k] > 1)
        d.ellipse([x - 5, yy - 5, x + 5, yy + 5], fill=g)
im.save(f'{OUT}/kev.png')

# NVD: CVEs published per year 2016 to 2026 for four products; four bars per year, left to right NVIDIA GPU display
# driver (brightest), Arm Mali kernel driver, Intel graphics drivers, AMD graphics drivers (dimmest).
N = D['nvd']; prods = ['NVIDIA GPU display driver', 'Arm Mali GPU kernel driver', 'Intel graphics drivers', 'AMD graphics drivers']
shade = [245, 185, 125, 80]
years = list(range(2016, 2027)); top = max(N[p]['years'].get(str(y), 0) for p in prods for y in years)
im, d = new(0)
bw = (W - 80) / len(years)
for k in (25, 50, 75, 100): d.line([(40, H - 40 - (H - 80) * k / top), (W - 40, H - 40 - (H - 80) * k / top)], fill=24)
for i, y in enumerate(years):
    for j, p in enumerate(prods):
        v = N[p]['years'].get(str(y), 0)
        x0 = 40 + i * bw + 6 + j * (bw - 12) / 4; x1 = x0 + (bw - 12) / 4 - 2
        if v: d.rectangle([x0, H - 40 - (H - 80) * v / top, x1, H - 40], fill=shade[j])
im.save(f'{OUT}/nvd.png')

# Cost of defenses on the M4 GPU: one group of three bars (the three trials) per measurement, height = time with the
# defense divided by time without it, on a scale from 0.6 (bottom) to 1.3 (top); the faint line is 1.0 (no cost).
T = D['mps_trials']
meas = [lambda t: t['gather'][0]['gather_chk'] / t['gather'][0]['gather_raw'],
        lambda t: t['gather'][1]['gather_chk'] / t['gather'][1]['gather_raw'],
        lambda t: t['chase'][0]['chase_chk'] / t['chase'][0]['chase_raw'],
        lambda t: t['chase'][1]['chase_chk'] / t['chase'][1]['chase_raw']] + \
       [(lambda k: (lambda t: t['threadgroup'][k]['tg_zero'] / t['threadgroup'][k]['tg_raw']))(k) for k in range(4)]
lo, hi = 0.6, 1.3
Yv = lambda v: H - 40 - (H - 80) * (min(max(v, lo), hi) - lo) / (hi - lo)
im, d = new(0)
for v in (0.7, 0.8, 0.9, 1.1, 1.2): d.line([(30, Yv(v)), (W - 30, Yv(v))], fill=22)
d.line([(30, Yv(1.0)), (W - 30, Yv(1.0))], fill=90, width=2)
gw = (W - 60) / len(meas)
for i, f in enumerate(meas):
    for j, t in enumerate(T):
        v = f(t); x0 = 30 + i * gw + 14 + j * (gw - 28) / 3; x1 = x0 + (gw - 28) / 3 - 4
        g = 245 if i >= 4 else 170
        d.rectangle([x0, min(Yv(v), Yv(1.0)), x1, max(Yv(v), Yv(1.0))], fill=g)
im.save(f'{OUT}/cost.png')
print('figures written to', OUT)
