# Figures for article 4.03: python3 scripts/art51.py issues/4/articles/03/images
# Greyscale, no text. Data from scripts/demo51_out.json (measured or fitted; the schedule figure is model-based).
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo51_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# Cover: a memory palace. A plan of rooms seen from above; a bright route visits one locus in each room.
random.seed(51)
im, d = new()
cols, rows = 5, 3; x0, y0, cw, ch = 40, 40, (W - 80) / 5, (H - 80) / 3
route = []
for r in range(rows):
    order = range(cols) if r % 2 == 0 else range(cols - 1, -1, -1)
    for c in order:
        x, y = x0 + c * cw, y0 + r * ch
        d.rectangle([x, y, x + cw, y + ch], outline=AX, width=2)
        for _ in range(4):  # furniture
            fx, fy = x + random.uniform(12, cw - 30), y + random.uniform(12, ch - 30)
            d.rectangle([fx, fy, fx + random.uniform(8, 22), fy + random.uniform(8, 22)], outline=DIM, width=1)
        route.append((x + random.uniform(25, cw - 25), y + random.uniform(25, ch - 25)))
for c in range(cols):  # doorways
    for r in range(rows):
        x, y = x0 + c * cw, y0 + r * ch
        if c < cols - 1: d.line([x + cw, y + ch / 2 - 12, x + cw, y + ch / 2 + 12], fill=BG, width=4)
        if r < rows - 1: d.line([x + cw / 2 - 12, y + ch, x + cw / 2 + 12, y + ch], fill=BG, width=4)
d.line(route, fill=HI, width=4)
for k, (x, y) in enumerate(route):
    s = 9 if k % 5 else 13
    d.ellipse([x - s, y - s, x + s, y + s], fill=HI if k % 5 == 0 else MID)
im.save(f'{OUT}/cover.png')

# Ebbinghaus: the seven savings points and the best power and exponential fits, log-time axis.
im, d = new(); E = D['ebbinghaus']
fit = {f['model']: f['params'] for f in E['fits']}
lt0, lt1 = math.log(0.2), math.log(1000)
def X(t): return 60 + (W - 100) * (math.log(t) - lt0) / (lt1 - lt0)
def Y(s): return H - 40 - (H - 80) * s / 65
d.line([60, H - 40, W - 30, H - 40], fill=AX, width=2); d.line([60, 30, 60, H - 40], fill=AX, width=2)
for t in (1, 24, 24 * 7, 24 * 30):  # hour, day, week, month ticks
    d.line([X(t), H - 40, X(t), H - 32], fill=AX, width=2)
def curve(f, col, w):
    pts = []
    for i in range(300):
        t = math.exp(lt0 + (lt1 - lt0) * i / 299); pts.append((X(t), Y(f(t))))
    d.line(pts, fill=col, width=w)
a, b = fit['exponential']; curve(lambda t: a * math.exp(-b * t), DIM, 3)
a2, b2, c2 = fit['exponential + floor']; curve(lambda t: a2 * math.exp(-b2 * t) + c2, AX, 2)
a3, b3 = fit['power']; curve(lambda t: a3 * t ** (-b3), HI, 4)
for t, s in zip(E['t_hours'], E['savings']):
    d.ellipse([X(t) - 8, Y(s) - 8, X(t) + 8, Y(s) + 8], fill=HI, outline=BG, width=2)
im.save(f'{OUT}/ebbinghaus.png')

# Schedules (model-based): x = reviews per item, y = recall at day 395; one dot per policy.
im, d = new(); S = D['schedules']
def sx(v): return 70 + (W - 120) * v / 130
def sy(v): return H - 50 - (H - 100) * v
d.line([70, H - 50, W - 40, H - 50], fill=AX, width=2); d.line([70, 40, 70, H - 50], fill=AX, width=2)
for v in (0.25, 0.5, 0.75, 1.0): d.line([64, sy(v), 76, sy(v)], fill=AX, width=2)
for s in S:
    x, y = sx(s['reviews_per_item']), sy(s['recall_day395'])
    tgt = s['policy'].startswith('target')
    r = 12 if tgt else 9
    d.ellipse([x - r, y - r, x + r, y + r], fill=HI if tgt else MID if 'Leitner' in s['policy'] or 'SM-2' in s['policy'] else DIM, outline=AX)
im.save(f'{OUT}/schedules.png')

# Rates: per-year works, 2020-2025 average over 2010-2019 average, sorted; log scale bars.
im, d = new(); C = sorted(D['counts']['phrases'], key=lambda c: c['rate_2020s'] / max(c['rate_2010s'], 0.1))
n = len(C); bw = (W - 100) / n
def ly(r): return H - 60 - (H - 110) * (math.log(r) + math.log(4)) / (math.log(25) + math.log(4))
base = ly(1)
for k, c in enumerate(C):
    r = c['rate_2020s'] / max(c['rate_2010s'], 0.1); x = 60 + k * bw
    col = HI if r > 2 else MID if r > 1.1 else DIM
    d.rectangle([x + 6, min(base, ly(r)), x + bw - 6, max(base, ly(r))], fill=col)
for x in range(60, W - 30, 16): d.line([x, base, x + 8, base], fill=AX, width=2)
im.save(f'{OUT}/rates.png')
print('figures written to', OUT)
