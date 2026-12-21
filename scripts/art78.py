# Figures for article 6.05: python3 scripts/art78.py issues/6/articles/05/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo78_out.json.
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo78_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
x0, x1, y0, y1 = 60, W - 40, H - 50, 40
def axes(d):
    d.line([(x0, y0), (x1, y0)], fill=90, width=1); d.line([(x0, y0), (x0, y1)], fill=90, width=1)

# Cover: a forecast fan. Many thin trajectories leave one bright point at the left; most stay in a narrow band,
# a few run off steeply upward or fall away, and a vertical rule marks "now".
random.seed(605)
im, d = new(4)
nowx = 250
for k in range(260):
    y = 300.0; pts = [(40, y)]
    drift = random.gauss(-0.25, 0.35); vol = random.uniform(1.0, 3.2)
    wild = random.random() < 0.06
    for x in range(44, W - 20, 4):
        if x > nowx and wild: drift -= 0.012
        y += drift + random.gauss(0, vol if x > nowx else 0.6)
        pts.append((x, y))
    shade = random.choice([150, 175, 200])
    d.line(pts, fill=(255 if wild else shade), width=2 if wild else 1)
d.line([(nowx, 30), (nowx, H - 30)], fill=230, width=2)
d.ellipse([34, 294, 46, 306], fill=255)
im.save(f'{OUT}/cover.png')

# Topics: one horizontal bar per topic cluster, length = prediction items; the darker inner part = items that
# also mention AI. Sorted by size.
T = sorted(D['topics'], key=lambda t: -t['items'])
im, d = new(); axes(d)
m = max(t['items'] for t in T); bh = (y0 - y1) / len(T)
for i, t in enumerate(T):
    yt = y1 + i * bh + 3; yb = yt + bh - 7
    d.rectangle([x0 + 2, yt, x0 + 2 + (x1 - x0 - 10) * t['items'] / m, yb], fill=110)
    d.rectangle([x0 + 2, yt, x0 + 2 + (x1 - x0 - 10) * t['items_mentioning_ai'] / m, yb], fill=235)
im.save(f'{OUT}/topics.png')

# History: share of top-level predictions that mention AI in each annual thread (bars, width ~ thread size on a
# log scale), 2010-2027; a faint bar for the cryptocurrency share.
Hh = [h for h in D['history'] if h['top_level']]
im, d = new(); axes(d)
for f in (0.25, 0.5, 0.75): d.line([(x0, y0 - f * (y0 - y1)), (x1, y0 - f * (y0 - y1))], fill=35)
yrs = list(range(2010, 2028)); bw = (x1 - x0) / len(yrs)
for h in Hh:
    i = yrs.index(h['year']); cx = x0 + (i + 0.5) * bw
    w = 4 + 9 * math.log10(1 + h['top_level']) / math.log10(500)
    d.rectangle([cx - w, min(y0 - 2, y0 - (h['ai_share'] or 0) * (y0 - y1)), cx + w, y0 - 1], fill=225 if h['year'] == 2027 else 160)
    d.rectangle([cx + w + 1, min(y0 - 2, y0 - (h['crypto_share'] or 0) * (y0 - y1)), cx + w + 4, y0 - 1], fill=70)
im.save(f'{OUT}/history.png')

# METR: 50% time horizon (log scale, 1 minute to 1,000 hours) by release date 2019-2028; dots for models
# (bright = state of the art), the fitted trend since 2023, and a fan of bootstrapped trends to the end of 2027.
P = D['metr']['points']; Mm = D['metr']
def yrs_(s): y, mth, dd = map(int, s.split('-')); return y + (mth - 1) / 12 + (dd - 1) / 365
def X(t): return x0 + (t - 2019) / (2028.2 - 2019) * (x1 - x0)
def Y(minutes): return y0 - (math.log10(max(minutes, 0.05)) - math.log10(0.05)) / (math.log10(60000) - math.log10(0.05)) * (y0 - y1)
im, d = new(); axes(d)
for mins in (1, 60, 60 * 16, 60 * 100):
    d.line([(x0, Y(mins)), (x1, Y(mins))], fill=40 if mins != 60 * 16 else 75)
d.line([(X(2026.97), y1), (X(2026.97), y0)], fill=90)
b = math.log2(2) * 365.25 / Mm['doubling_days_point']
# fan: from the end-2026 central level, slopes from the 10th to 90th percentile doubling times
lo10, mid50, hi90 = Mm['doubling_days_p10_p50_p90']
start = Mm['horizon_hours_end2026'][1] * 60
for dd, shade in ((lo10, 120), (hi90, 120), (mid50, 200)):
    pts = [(X(2027 + k / 20), Y(start * 2 ** (365.25 * (k / 20) / dd))) for k in range(0, 21)]
    d.line(pts, fill=shade, width=2 if shade == 200 else 1)
for r in P:
    t = yrs_(r['date']); c = 230 if r['sota'] else 110
    if r.get('lo') and r.get('hi'): d.line([(X(t), Y(r['lo'])), (X(t), Y(r['hi']))], fill=70)
    d.ellipse([X(t) - 4, Y(r['p50_min']) - 4, X(t) + 4, Y(r['p50_min']) + 4], fill=c)
im.save(f'{OUT}/metr.png')

# CVE: CVEs published per quarter in the NVD, 2016-2026 (bars), and CISA KEV additions per year (bright ticks,
# separate scale, 2021-2026).
Q = D['nvd_quarterly']; mq = max(q['published'] for q in Q)
im, d = new(); axes(d)
bw = (x1 - x0) / len(Q)
for i, q in enumerate(Q):
    h = q['published'] / mq * (y0 - y1)
    d.rectangle([x0 + i * bw + 1, y0 - h, x0 + (i + 1) * bw - 2, y0 - 1], fill=200 if q['quarter'] >= '2026' else 120)
K = D['kev_yearly']; mk = max(K.values())
for y, v in K.items():
    qi = (int(y) - 2016) * 4
    xa, xb = x0 + qi * bw, x0 + (qi + 4) * bw
    yy = y0 - v / mk * (y0 - y1) * 0.5
    d.line([(xa + 2, yy), (xb - 3, yy)], fill=255, width=3)
im.save(f'{OUT}/cve.png')

# Track record: share of graded HN predictions that came true cleanly, by the year they were about (hnpredictions.com
# grading), with 95% Wilson intervals; dot size ~ number graded. A faint line at 50%.
R = D['track_record_hnpredictions']
im, d = new(); axes(d)
d.line([(x0, y0 - 0.5 * (y0 - y1)), (x1, y0 - 0.5 * (y0 - y1))], fill=60)
for f in (0.25, 0.75): d.line([(x0, y0 - f * (y0 - y1)), (x1, y0 - f * (y0 - y1))], fill=30)
ys = [r['year'] for r in R]; ya, yb = min(ys) - 0.5, max(ys) + 0.5
for r in R:
    cx = x0 + (r['year'] - ya) / (yb - ya) * (x1 - x0)
    lo, hi = r['wilson95']
    d.line([(cx, y0 - lo * (y0 - y1)), (cx, y0 - hi * (y0 - y1))], fill=110, width=2)
    rad = 2 + 2.2 * math.log10(r['graded'])
    cy = y0 - r['clean_rate'] * (y0 - y1)
    d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=230)
    cy2 = y0 - r['half_credit_rate'] * (y0 - y1)
    d.line([(cx - rad, cy2), (cx + rad, cy2)], fill=150, width=2)
im.save(f'{OUT}/track.png')
print('figures written to', OUT)
