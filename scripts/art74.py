# Figures for article 6.02: python3 scripts/art74.py issues/6/articles/02/images
# Grayscale, no text. Data from scripts/demo74_out.json (scripts/demo74.py); the cover is an original composition.
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo74_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
x0, x1, y0, y1 = 60, W - 40, H - 50, 40
def frame(d): d.line([x0, y0, x1, y0], fill=AX); d.line([x0, y0, x0, y1], fill=AX)

# Cover: a staircase of many small blocks rising toward one tall block; the small ones drawn as wireframes,
# a few filled, suggesting small models assembled cheaply beside a large one.
random.seed(602)
im, d = new(4)
n = 22; base = 440; left = 40; w = 20
for i in range(n):
    hgt = 14 + i * 13 + random.randint(-4, 4)
    x = left + i * (w + 6)
    for k in range(0, hgt, 7):
        d.line([x, base - k, x + w, base - k], fill=60 + i * 3)
    d.rectangle([x, base - hgt, x + w, base], outline=120 + i * 4, width=1)
    if i % 5 == 3: d.rectangle([x + 3, base - hgt + 3, x + w - 3, base - 3], fill=200)
d.rectangle([left + n * (w + 6) + 10, 40, left + n * (w + 6) + 70, base], outline=245, width=3)
for k in range(48, base, 10): d.line([left + n * (w + 6) + 14, k, left + n * (w + 6) + 66, k], fill=40)
im = im.filter(ImageFilter.GaussianBlur(0.3)); im.save(f'{OUT}/cover.png')

# Memory: log GB against log params, one line per method; bands at 24, 32, 80, 128 GB.
im, d = new(); frame(d)
sizes = [0.135, 0.5, 1.5, 3, 7, 14]
lx = lambda n: x0 + (math.log10(n) - math.log10(0.1)) / (math.log10(20) - math.log10(0.1)) * (x1 - x0)
ly = lambda g: y0 - (math.log10(g) - math.log10(1)) / (math.log10(300) - math.log10(1)) * (y0 - y1)
for g in (24, 32, 80, 128): d.line([x0, ly(g), x1, ly(g)], fill=45, width=1)
rows = D['memory']
for i, r in enumerate(rows):
    pts = [(lx(s), ly(r['gb'][str(s)])) for s in sizes]
    c = HI - i * 22
    d.line(pts, fill=c, width=3 if i in (0, len(rows) - 1) else 2)
    for p in pts: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=c)
im.save(f'{OUT}/memory.png')

# Budgets: paired bars (Chinchilla N tall, overtrained N short) for four budgets, log scale.
im, d = new(); frame(d)
B = D['budgets']
ly = lambda n: y0 - (math.log10(n) - 7.5) / (11 - 7.5) * (y0 - y1)
for i, b in enumerate(B):
    cx = x0 + (i + 0.5) * (x1 - x0) / len(B)
    d.rectangle([cx - 46, ly(b['chinchilla_N']), cx - 6, y0], fill=MID)
    d.rectangle([cx + 6, ly(b['overtrain_N']), cx + 46, y0], fill=DIM, outline=HI)
im.save(f'{OUT}/budgets.png')

# Speedrun: record minutes (log) against date.
import datetime as dt
im, d = new(); frame(d)
S = D['speedrun']
t = [dt.date.fromisoformat(r['date']).toordinal() for r in S]
t0, t1 = min(t), max(t)
lx = lambda v: x0 + (v - t0) / (t1 - t0) * (x1 - x0)
ly = lambda m: y0 - (math.log10(m) - math.log10(0.5)) / (math.log10(60) - math.log10(0.5)) * (y0 - y1)
for m in (1, 10): d.line([x0, ly(m), x1, ly(m)], fill=40)
pts = []
for v, r in zip(t, S):
    p = (lx(v), ly(r['minutes']))
    if pts: pts.append((p[0], pts[-1][1]))
    pts.append(p)
d.line(pts, fill=HI, width=2)
for v, r in zip(t, S): d.ellipse([lx(v) - 2, ly(r['minutes']) - 2, lx(v) + 2, ly(r['minutes']) + 2], fill=MID)
im.save(f'{OUT}/speedrun.png')

# Optimizer curves: validation bpb against step, AdamW dim, Muon bright, two seeds each.
im, d = new(); frame(d)
EP = D['exp_pretrain']
allv = [v for r in EP for _, v in r['curve']]
lo, hi = min(allv) - 0.05, min(max(allv), min(allv) + 2.5)
steps = max(s for r in EP for s, _ in r['curve'])
lx = lambda s: x0 + s / steps * (x1 - x0)
ly = lambda v: y0 - (min(v, hi) - lo) / (hi - lo) * (y0 - y1)
for r in EP:
    c = HI if r['opt'] == 'muon' else 95
    d.line([(lx(s), ly(v)) for s, v in r['curve']], fill=c, width=3 if r['opt'] == 'muon' else 2)
im.save(f'{OUT}/optim.png')

# Adaptation: prose bpb (x, lower = left) vs Python bpb (y, higher = up = more forgetting); base as a ring.
im, d = new(); frame(d)
EA = D['exp_adapt']; base = EA['base']; R = EA['runs']
xs = [r['prose_bpb'] for r in R] + [base['prose_bpb']]; ys = [r['python_bpb'] for r in R] + [base['python_bpb']]
xa, xb = min(xs) - 0.05, max(xs) + 0.05; ya, yb = min(ys) - 0.05, max(ys) + 0.05
lx = lambda v: x0 + (v - xa) / (xb - xa) * (x1 - x0)
ly = lambda v: y0 - (v - ya) / (yb - ya) * (y0 - y1)
bx, by = lx(base['prose_bpb']), ly(base['python_bpb'])
d.ellipse([bx - 9, by - 9, bx + 9, by + 9], outline=HI, width=2)
for r in R:
    px, py = lx(r['prose_bpb']), ly(r['python_bpb'])
    if r['kind'] == 'full': d.rectangle([px - 6, py - 6, px + 6, py + 6], fill=HI)
    elif r['kind'] == 'lora32': d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=MID)
    else: d.polygon([(px, py - 7), (px + 7, py + 6), (px - 7, py + 6)], outline=MID, fill=DIM)
im.save(f'{OUT}/adapt.png')
print('ok')
