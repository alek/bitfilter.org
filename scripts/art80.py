# Figures for article 6.07 (NeurIPS 2026): python3 scripts/art80.py issues/6/articles/07/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo80_out.json.
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo80_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
x0, x1, y0, y1 = 60, W - 40, H - 50, 40
def axes(d):
    d.line([(x0, y0), (x1, y0)], fill=90, width=1); d.line([(x0, y0), (x0, y1)], fill=90, width=1)

# Cover: three clouds of dots, one dot per accepted paper, for the three host cities (Sydney largest, left; Paris
# middle; Atlanta right). Within a cloud, a dot's angle is set by its topic cluster and its radius at random, so the
# topics form spokes; thin arcs join the clouds.
random.seed(607)
im, d = new(3)
centers = [(205, 255, 175), (455, 170, 105), (585, 330, 115)]
K = max(p[1] for p in D['cover_points']) + 1
for (cx, cy, R) in centers:
    pass
for a, b in ((0, 1), (1, 2), (0, 2)):
    (ax, ay, _), (bx, by, _) = centers[a], centers[b]
    mx, my = (ax + bx) / 2, (ay + by) / 2 - 60
    pts = [((1 - t) ** 2 * ax + 2 * (1 - t) * t * mx + t * t * bx, (1 - t) ** 2 * ay + 2 * (1 - t) * t * my + t * t * by) for t in [i / 60 for i in range(61)]]
    d.line(pts, fill=70, width=1)
for s, k, r in D['cover_points']:
    if s > 2: continue
    cx, cy, R = centers[s]
    ang = 2 * math.pi * (k + random.uniform(0.15, 0.85)) / K
    rad = R * math.sqrt(r)
    x, y = cx + rad * math.cos(ang), cy + rad * math.sin(ang)
    shade = 255 if k < 4 else (200 if k < 12 else 140)
    d.point((x, y), fill=shade)
    if k < 2: d.point((x + 1, y), fill=shade)
im.save(f'{OUT}/cover.png')

# Growth: main-track submissions (tall bars) and acceptances (bright inner bars) per year, 2000-2026, log scale.
Hh = D['history']
im, d = new(); axes(d)
lo, hi = math.log10(100), math.log10(40000)
def Y(v): return y0 - (math.log10(v) - lo) / (hi - lo) * (y0 - y1)
for v in (1000, 10000):
    d.line([(x0, Y(v)), (x1, Y(v))], fill=45)
years = list(range(2000, 2027)); bw = (x1 - x0) / len(years)
for h in Hh:
    i = years.index(h['year']); xa = x0 + i * bw + 2; xb = x0 + (i + 1) * bw - 2
    d.rectangle([xa, Y(h['submitted']), xb, y0 - 1], fill=110 if h['year'] < 2026 else 170)
    d.rectangle([xa + 3, Y(h['accepted']), xb - 3, y0 - 1], fill=200 if h['year'] < 2026 else 255)
im.save(f'{OUT}/growth.png')

# Trends: a slope chart of title-term shares, 2024 (left), 2025 (middle) and 2026 (right), one line per term;
# bright lines for terms whose share grew by half or more from 2024 to 2026, dark for those that fell.
T = D['terms']
im, d = new(); axes(d)
mx = max(max(t['2024'], t['2025'], t['2026']) for t in T)
xs = [x0 + 40, (x0 + x1) / 2, x1 - 40]
for t in T:
    v = [t['2024'], t['2025'], t['2026']]
    pts = [(xs[i], y0 - 6 - v[i] / mx * (y0 - y1 - 10)) for i in range(3)]
    g = (v[2] + 1e-4) / (v[0] + 1e-4)
    shade = 255 if g >= 1.5 else (60 if g < 0.85 else 130)
    d.line(pts, fill=shade, width=2 if shade == 255 else 1)
    for p in pts: d.ellipse([p[0] - 2.5, p[1] - 2.5, p[0] + 2.5, p[1] + 2.5], fill=shade)
for x in xs: d.line([(x, y1), (x, y0)], fill=40)
im.save(f'{OUT}/trends.png')

# Sites: for each host city (Sydney, Paris, Atlanta, left to right), a stacked bar of main-track and E&D papers:
# bar height ~ number of papers; bright band = share with at least one author at a Chinese institution, middle band =
# share with a US institution, by the crude affiliation keywords of demo80.py (papers can count in both).
G = D['geo_by_site_2026']
im, d = new(); axes(d)
mxn = max(G[s]['n'] for s in G)
for i, s in enumerate(('Sydney', 'Paris', 'Atlanta')):
    g = G[s]; xa = x0 + 40 + i * 200; xb = xa + 120
    top = y0 - g['n'] / mxn * (y0 - y1)
    d.rectangle([xa, top, xb, y0 - 1], fill=70)
    h = y0 - top
    d.rectangle([xa, y0 - g['any_cn'] * h, xa + 58, y0 - 1], fill=245)
    d.rectangle([xa + 62, y0 - g['any_us'] * h, xb, y0 - 1], fill=160)
im.save(f'{OUT}/sites.png')

# Topics: horizontal bars, one per NMF topic of 2026 titles, longest first (the first is a catch-all).
Tp = D['nmf']['topics']
im, d = new(); axes(d)
m = max(t['papers'] for t in Tp); bh = (y0 - y1) / len(Tp)
for i, t in enumerate(Tp):
    yt = y1 + i * bh + 2; yb = yt + bh - 5
    d.rectangle([x0 + 2, yt, x0 + 2 + (x1 - x0 - 10) * t['papers'] / m, yb], fill=90 if i == 0 else 200)
im.save(f'{OUT}/topics.png')
print('figures written to', OUT)
