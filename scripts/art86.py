# Figures for article 7.01: python3 scripts/art86.py issues/7/articles/01/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo86_out.json; borough
# outlines from scripts/demo70_geo/boroughs.geojson (NYC Department of City Planning, via NYC Open Data).
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo86_out.json'))
B = json.load(open(f'{HERE}/demo70_geo/boroughs.geojson'))['features']
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

def projector(box, w, h, pad=14):
    lon0, lat0, lon1, lat1 = box; k = math.cos(math.radians((lat0 + lat1) / 2))
    sx = (w - 2 * pad) / ((lon1 - lon0) * k); sy = (h - 2 * pad) / (lat1 - lat0); s = min(sx, sy)
    ox = (w - (lon1 - lon0) * k * s) / 2; oy = (h - (lat1 - lat0) * s) / 2
    return lambda lon, lat: (ox + (lon - lon0) * k * s, h - oy - (lat - lat0) * s)
def polys(f):
    g = f['geometry']; return [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
def draw_boros(d, P, fill, line):
    for f in B:
        for poly in polys(f):
            pts = [P(x, y) for x, y in poly[0][::3]]
            if len(pts) > 2: d.polygon(pts, fill=fill, outline=line)

# Cover: Canal Street at night as a grid of lit windows. Each place in the article is one window in a row of
# buildings; its brightness follows its category, closed places are dark frames, and the one window lit white is
# Dimes, the restaurant that named a scene.
random.seed(701)
im, d = new(4)
P = D['places']; random.shuffle(P)
tone = {'club': 235, 'music': 200, 'bar': 180, 'word': 160, 'shop': 140, 'art': 215, 'screen': 120, 'public': 95}
x = 18; i = 0; lit = False
while x < W - 30:
    bw = random.randint(60, 110); bh = random.randint(220, 430); top = H - bh
    d.rectangle([x, top, x + bw, H], fill=22)
    for yy in range(top + 12, H - 20, 22):
        for xx in range(x + 8, x + bw - 14, 18):
            if random.random() < 0.55:
                p = P[i % len(P)]; i += 1
                g = tone[p['cat']] - random.randint(0, 60)
                if p['name'] == 'Dimes': g = 250 if not lit else 140; lit = True
                if p['status'].startswith(('closed', 'closing')): d.rectangle([xx, yy, xx + 9, yy + 12], outline=90)
                else: d.rectangle([xx, yy, xx + 9, yy + 12], fill=max(30, g))
    x += bw + random.randint(4, 14)
d.rectangle([0, H - 14, W, H], fill=50)
im.save(f'{OUT}/cover.png')

# Map: the five boroughs, the places of this article (squares: words and shops; circles: music, clubs and bars;
# diamonds: art and screens; triangles: public places; hollow: closed or closing), over faint dots for the venues
# of the two earlier bitfilter New York maps (4.10 and 5.10).
im, d = new(0)
Pj = projector((-74.06, 40.57, -73.76, 40.85), W, H)
draw_boros(d, Pj, 28, 70)
for lon, lat in D['prev_points']:
    x, y = Pj(lon, lat); d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=95)
for p in D['places']:
    x, y = Pj(p['lon'], p['lat']); r = 5; closed = p['status'].startswith(('closed', 'closing'))
    f = None if closed else 245; o = 245
    if p['cat'] in ('word', 'shop'): d.rectangle([x - r, y - r, x + r, y + r], fill=f, outline=o)
    elif p['cat'] in ('music', 'club', 'bar'): d.ellipse([x - r, y - r, x + r, y + r], fill=f, outline=o)
    elif p['cat'] in ('art', 'screen'): d.polygon([(x, y - r - 1), (x + r + 1, y), (x, y + r + 1), (x - r - 1, y)], fill=f, outline=o)
    else: d.polygon([(x, y - r - 1), (x + r + 1, y + r), (x - r - 1, y + r)], fill=f, outline=o)
im.save(f'{OUT}/map.png')

# Downtown inset: the same marks for the Lower East Side, Chinatown, SoHo and the East Village only.
im, d = new(0)
Pj = projector((-74.008, 40.708, -73.975, 40.733), W, H)
draw_boros(d, Pj, 28, 70)
for p in D['places']:
    x, y = Pj(p['lon'], p['lat'])
    if not (0 < x < W and 0 < y < H): continue
    r = 8; closed = p['status'].startswith(('closed', 'closing')); f = None if closed else 245
    if p['cat'] in ('word', 'shop'): d.rectangle([x - r, y - r, x + r, y + r], fill=f, outline=245, width=2)
    elif p['cat'] in ('music', 'club', 'bar'): d.ellipse([x - r, y - r, x + r, y + r], fill=f, outline=245, width=2)
    elif p['cat'] in ('art', 'screen'): d.polygon([(x, y - r - 2), (x + r + 2, y), (x, y + r + 2), (x - r - 2, y)], fill=f, outline=245)
    else: d.polygon([(x, y - r - 2), (x + r + 2, y + r), (x - r - 2, y + r)], fill=f, outline=245)
im.save(f'{OUT}/downtown.png')

# Attention curves: one strip per artifact, monthly Wikipedia pageviews January 2020 to November 2026, each
# scaled to its own peak (linear), in the order of the caption; a vertical line at
# January 2024 and at January 2026.
ORDER = D['curve_order']
im, d = new(0)
months = sorted({m for c in D['curves'].values() for m in c})
n = len(ORDER); sh = (H - 20) / n; x0, x1 = 20, W - 20
def X(i): return x0 + (x1 - x0) * i / (len(months) - 1)
for k in ('202401', '202601'):
    if k in months: d.line([(X(months.index(k)), 6), (X(months.index(k)), H - 6)], fill=70)
for j, t in enumerate(ORDER):
    c = D['curves'][t]; peak = max(c.values()) or 1; base = 10 + (j + 1) * sh - 3
    pts = []
    for i, m in enumerate(months):
        v = c.get(m, 0); f = v / peak
        pts.append((X(i), base - f * (sh - 6)))
    d.polygon([(x0, base)] + pts + [(x1, base)], fill=60 + int(150 * j / max(1, n - 1)) % 150 + 50)
    d.line(pts, fill=240, width=1)
im.save(f'{OUT}/curves.png')

# Rising and fading: one bar per artifact, the ratio of its 2026 monthly average to its 2024 monthly average on a
# log scale centered on 1 (no change); bars to the right rose, bars to the left fell. Order as in the caption.
im, d = new(0)
R = D['ratio_order']; bh = (H - 20) / len(R); cx = W / 2
d.line([(cx, 6), (cx, H - 6)], fill=90)
for j, (t, r) in enumerate(R):
    L = max(-1.0, min(1.6, math.log10(r))) / 1.6 * (W / 2 - 30); y = 10 + j * bh
    d.rectangle([min(cx, cx + L), y + 2, max(cx, cx + L), y + bh - 3], fill=235 if L > 0 else 120)
im.save(f'{OUT}/rising.png')
print('figures written to', OUT)
