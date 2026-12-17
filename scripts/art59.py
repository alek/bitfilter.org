# Figures for article 4.11: python3 scripts/art59.py issues/4/articles/11/images
# Greyscale, no text. Data from scripts/demo59_out.json (KPMG Venture Pulse Q3'26 chart labels, PitchBook data; FRED; PitchBook-NVCA).
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo59_out.json'))
import csv
rows = list(csv.DictReader(open(f'{HERE}/demo59_data/kpmg_venture_pulse_q3_2026.csv')))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
T = len(rows); L, R, TOP, BOT = 60, 40, 40, 50
def qx(i): return L + (W - L - R) * i / (T - 1)
def axes(d):
    d.line([L, H - BOT, W - R, H - BOT], fill=AX); d.line([L, TOP, L, H - BOT], fill=AX)
    for i in range(0, T, 4): d.line([qx(i), H - BOT, qx(i), H - BOT + 6], fill=AX)  # year ticks at each Q1
def dashed(d, pts, col, w=1):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for t in range(0, 10, 2):
            a0, a1 = t / 10, (t + 1) / 10
            d.line([x0 + (x1 - x0) * a0, y0 + (y1 - y0) * a0, x0 + (x1 - x0) * a1, y0 + (y1 - y0) * a1], fill=col, width=w)

# Cover: a few towering bars among many short ones (concentration), on a dim grid of small squares (deal count).
random.seed(59)
im, d = new()
for x in range(20, W - 20, 12):
    for y in range(20, H - 20, 12):
        if random.random() < 0.55: d.rectangle([x, y, x + 3, y + 3], fill=28)
xs = list(range(40, W - 40, 9))
for i, x in enumerate(xs):
    h = 8 + random.paretovariate(1.6) * 6
    h = min(h, 60) if i not in (51, 52, 60) else (H - 80 if i == 51 else (H - 140 if i == 52 else H - 260))
    col = HI if h > 100 else (MID if h > 30 else DIM)
    d.rectangle([x, H - 40 - h, x + 5, H - 40], fill=col)
im.save(f'{OUT}/cover.png')

# Quarterly deal value: global (bright), US (mid), global outside unicorn rounds (dashed), 2020Q1-2026Q3, linear $0-320B.
im, d = new(); axes(d)
def ay(v, top=320): return H - BOT - (H - BOT - TOP) * v / top
for v in (100, 200, 300): d.line([L - 5, ay(v), L, ay(v)], fill=AX)
g = [float(r['global']) for r in rows]; us = [float(r['us']) for r in rows]; ex = D['ex_unicorn_global']
d.line([(qx(i), ay(v)) for i, v in enumerate(g)], fill=HI, width=3)
d.line([(qx(i), ay(v)) for i, v in enumerate(us)], fill=MID, width=2)
dashed(d, [(qx(i), ay(v)) for i, v in enumerate(ex)], AX, 2)
k = D['quarters'].index('2022Q3'); d.line([qx(k), TOP, qx(k), H - BOT], fill=DIM)
im.save(f'{OUT}/quarters.png')

# Shares: US share of global deal value (bright), unicorn-round share (mid), corporate-participation share (dashed), 0-1.
im, d = new(); axes(d)
def sy(s): return H - BOT - (H - BOT - TOP) * s
for v in (0.25, 0.5, 0.75): d.line([L - 5, sy(v), L, sy(v)], fill=AX)
for key, col, w, dash in ((D['concentration']['us_share_of_global'], HI, 3, False), (D['shares']['unicorn_rounds_share_global'], MID, 2, False), (D['shares']['cvc_share_global'], AX, 2, True)):
    pts = [(qx(i), sy(v)) for i, v in enumerate(key)]
    (dashed(d, pts, col, w) if dash else d.line(pts, fill=col, width=w))
im.save(f'{OUT}/shares.png')

# Country residuals from the two-way fixed-effects decomposition: one row per country, one cell per quarter;
# brightness above mid-gray = above the common factor, darker = below. Rows: US, China, UK, India (labels in caption).
im, d = new()
names = ['us_residual', 'china_residual', 'uk_residual', 'india_residual']
rh = (H - 80) / len(names); cw = (W - 80) / T
for j, n in enumerate(names):
    for i, v in enumerate(D['panel'][n]):
        c = int(max(0, min(255, 110 + v * 220)))
        x0 = 40 + i * cw; y0 = 40 + j * rh
        d.rectangle([x0 + 1, y0 + 4, x0 + cw - 1, y0 + rh - 4], fill=c)
for i in range(0, T, 4): d.line([40 + i * cw, H - 36, 40 + i * cw, H - 30], fill=AX)
im.save(f'{OUT}/residuals.png')

# Liquidity: annual global deal value (left bar, mid) and exit value (right bar, bright), 2020-2026 YTD, 0-2,600 $B.
im, d = new()
yrs = [str(y) for y in range(2020, 2027)]; by = D['by_year']
d.line([L, H - BOT, W - R, H - BOT], fill=AX); d.line([L, TOP, L, H - BOT], fill=AX)
def ly(v, top=2600): return H - BOT - (H - BOT - TOP) * v / top
for v in (500, 1000, 1500, 2000, 2500): d.line([L - 5, ly(v), L, ly(v)], fill=AX)
bw = (W - L - R) / len(yrs)
for i, y in enumerate(yrs):
    x = L + i * bw + bw * 0.2
    d.rectangle([x, ly(by[y]['invest']), x + bw * 0.28, H - BOT], fill=MID)
    d.rectangle([x + bw * 0.32, ly(by[y]['exit']), x + bw * 0.6, H - BOT], fill=HI)
im.save(f'{OUT}/liquidity.png')

# Rank-size: log valuation against log(rank - 1/2) for the 15 most valuable VC-backed companies (PitchBook, Sep 30, 2026),
# with the fitted lines for all 15 (bright) and ranks 3-15 (mid).
im, d = new()
vals = [1187.7, 1018.0, 198.2, 141.0, 91.8, 71.9, 70.4, 54.5, 50.6, 49.3, 49.3, 41.9, 40.0, 39.0, 32.0]
lx = [math.log(i + 0.5) for i in range(15)]; lv = [math.log(v) for v in vals]
x0, x1 = min(lx), max(lx); y0, y1 = math.log(25), math.log(1500)
def px(x): return L + (W - L - R) * (x - x0) / (x1 - x0)
def py(y): return H - BOT - (H - BOT - TOP) * (y - y0) / (y1 - y0)
d.line([L, H - BOT, W - R, H - BOT], fill=AX); d.line([L, TOP, L, H - BOT], fill=AX)
for v in (50, 100, 500, 1000): d.line([L - 5, py(math.log(v)), L, py(math.log(v))], fill=AX)
def fit(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    b = sum((a - mx) * (c - my) for a, c in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs); return my - b * mx, b
a, b = fit(lx, lv); d.line([px(x0), py(a + b * x0), px(x1), py(a + b * x1)], fill=HI, width=2)
a3, b3 = fit([math.log(i - 0.5) for i in range(1, 14)], lv[2:])
d.line([px(lx[2]), py(a3 + b3 * math.log(0.5)), px(x1), py(a3 + b3 * math.log(12.5))], fill=MID, width=2)
for x, y in zip(lx, lv): d.ellipse([px(x) - 5, py(y) - 5, px(x) + 5, py(y) + 5], outline=HI, width=2)
im.save(f'{OUT}/ranksize.png')

# Business formation: monthly mean US business applications per year (mid bars) and high-propensity applications (bright bars), 2017-2026.
im, d = new()
bf = D['business_formation']; ys = [str(y) for y in range(2017, 2027)]
d.line([L, H - BOT, W - R, H - BOT], fill=AX); d.line([L, TOP, L, H - BOT], fill=AX)
def fy(v, top=550000): return H - BOT - (H - BOT - TOP) * v / top
for v in (100000, 200000, 300000, 400000, 500000): d.line([L - 5, fy(v), L, fy(v)], fill=AX)
bw = (W - L - R) / len(ys)
for i, y in enumerate(ys):
    x = L + i * bw + bw * 0.2
    d.rectangle([x, fy(bf['all_monthly_mean'][y]), x + bw * 0.6, H - BOT], fill=MID)
    d.rectangle([x + bw * 0.15, fy(bf['high_propensity_monthly_mean'][y]), x + bw * 0.45, H - BOT], fill=HI)
im.save(f'{OUT}/formation.png')
print('ok')
