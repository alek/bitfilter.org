# Figures for article 4.10: python3 scripts/art58.py issues/4/articles/10/images
# Greyscale, no text. Data from scripts/demo58_out.json and scripts/demo54_boroughs.json (NYC Open Data, simplified).
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f'{HERE}/demo58_out.json')); B = json.load(open(f'{HERE}/demo54_boroughs.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

LON0, LON1, LAT0, LAT1 = -74.030, -73.890, 40.664, 40.780
K = math.cos(math.radians(40.72))
S = min((W - 40) / ((LON1 - LON0) * K), (H - 40) / (LAT1 - LAT0))
ox = (W - (LON1 - LON0) * K * S) / 2; oy = (H - (LAT1 - LAT0) * S) / 2
def P(lon, lat): return (ox + (lon - LON0) * K * S, H - oy - (lat - LAT0) * S)
def outlines(d, fill, width):
    for polys in B.values():
        for ring in polys:
            d.line([P(x, y) for x, y in ring] + [P(*ring[0])], fill=fill, width=width)
MUSEUMS = {'New Museum', 'Whitney Museum', 'MoMA PS1', 'Brooklyn Museum'}
def shape(v):
    if v['kind'] == 'crossover' or v['name'] in MUSEUMS or v['name'] == 'BAM': return 'square'
    if v['kind'] in ('theater', 'dance'): return 'circle'
    if v['kind'] in ('music', 'club'): return 'diamond'
    return 'triangle'

# Cover: fine outlines, bright clustered points for active rooms, hollow rings for closed or moving ones, faint arcs inside clusters.
random.seed(58)
im, d = new(); outlines(d, DIM, 1)
act = [P(v['latlon'][1], v['latlon'][0]) for v in D['venues'] if v['status'] == 'active']
gone = [P(v['latlon'][1], v['latlon'][0]) for v in D['venues'] if v['status'] != 'active']
for _ in range(70):
    (x1, y1), (x2, y2) = random.sample(act, 2)
    if math.hypot(x2 - x1, y2 - y1) > 160: continue
    mx, my = (x1 + x2) / 2 + random.uniform(-20, 20), (y1 + y2) / 2 - random.uniform(10, 40)
    d.line([((1 - t) ** 2 * x1 + 2 * (1 - t) * t * mx + t * t * x2, (1 - t) ** 2 * y1 + 2 * (1 - t) * t * my + t * t * y2) for t in [i / 24 for i in range(25)]], fill=60, width=1)
for x, y in act:
    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=MID); d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=HI)
for x, y in gone:
    d.ellipse([x - 8, y - 8, x + 8, y + 8], outline=HI, width=2)
im.save(f'{OUT}/cover.png')

# Map: markers by kind; hollow for closed or between homes; rings around the three clusters (1.5 km radius).
im, d = new(); outlines(d, AX, 2)
r_px = 1.5 / 111.0 * S
for lat, lon in ((40.7298, -73.9867), (40.7144, -73.9930), (40.6866, -73.9776)):
    cx, cy = P(lon, lat); d.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], outline=DIM, width=1)
for v in D['venues']:
    lat, lon = v['latlon']; x, y = P(lon, lat); hollow = v['status'] != 'active'; r = 7
    f = None if hollow else HI; o = MID if hollow else HI; s = shape(v)
    if s == 'square': d.rectangle([x - r, y - r, x + r, y + r], fill=f, outline=o, width=2)
    elif s == 'circle': d.ellipse([x - r, y - r, x + r, y + r], fill=f, outline=o, width=2)
    elif s == 'diamond': d.polygon([(x, y - r - 2), (x + r + 2, y), (x, y + r + 2), (x - r - 2, y)], fill=f, outline=o)
    else: d.polygon([(x, y - r - 2), (x - r, y + r), (x + r, y + r)], fill=f, outline=o)
im.save(f'{OUT}/map.png')

# Lifespans: one bar per organization, 1975-2026 compressed before 2005; filled = operating, hollow = closed.
L = sorted(D['lifespans'], key=lambda e: (e['start'], e['end'] or 2027))
im, d = new()
def X(y):
    if y < 2005: return 60 + (y - 1975) * 2.0
    return 120 + (W - 160) * (y - 2005) / 22
d.line([60, H - 30, W - 30, H - 30], fill=AX, width=2)
for y in (1975, 2005, 2010, 2015, 2020, 2025):
    d.line([X(y), H - 30, X(y), H - 22], fill=AX, width=2)
d.line([X(2023), 20, X(2023), H - 30], fill=DIM, width=1); d.line([X(2026), 20, X(2026), H - 30], fill=DIM, width=1)
bh = (H - 70) / len(L)
for i, e in enumerate(L):
    y0 = 25 + i * bh; y1 = y0 + bh * 0.62
    x0 = X(e['start']); x1 = X(e['end'] if e['end'] else 2026.9)
    if e['end']: d.rectangle([x0, y0, max(x1, x0 + 3), y1], outline=HI, width=2)
    else: d.rectangle([x0, y0, x1, y1], fill=MID)
im.save(f'{OUT}/lifespans.png')
print('figures written to', OUT)
