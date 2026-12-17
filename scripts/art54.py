# Figures for article 4.06: python3 scripts/art54.py issues/4/articles/06/images
# Greyscale, no text. Data from scripts/demo54_out.json and scripts/demo54_boroughs.json (NYC Open Data, simplified).
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f'{HERE}/demo54_out.json')); B = json.load(open(f'{HERE}/demo54_boroughs.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# Map projection: equirectangular with cos(latitude) correction, framed on lower Manhattan, north Brooklyn and west Queens.
LON0, LON1, LAT0, LAT1 = -74.035, -73.895, 40.648, 40.808
K = math.cos(math.radians(40.73))
sx = (W - 40) / ((LON1 - LON0) * K); sy = (H - 40) / (LAT1 - LAT0); S = min(sx, sy)
ox = (W - (LON1 - LON0) * K * S) / 2; oy = (H - (LAT1 - LAT0) * S) / 2
def P(lon, lat): return (ox + (lon - LON0) * K * S, H - oy - (lat - LAT0) * S)
def outlines(d, fill, width):
    for name, polys in B.items():
        for ring in polys:
            d.line([P(x, y) for x, y in ring] + [P(*ring[0])], fill=fill, width=width)

# Cover: outlines in fine lines, bright points at active venues, faint arcs for the documented lineages.
random.seed(54)
im, d = new(); outlines(d, DIM, 1)
V = {v['name']: v for v in D['venues']}
pts = [P(v['latlon'][1], v['latlon'][0]) for v in D['venues'] if v['status'] == 'active']
for _ in range(60):
    (x1, y1), (x2, y2) = random.sample(pts, 2)
    mx, my = (x1 + x2) / 2 + random.uniform(-40, 40), (y1 + y2) / 2 - random.uniform(20, 70)
    arc = [((1 - t) ** 2 * x1 + 2 * (1 - t) * t * mx + t * t * x2, (1 - t) ** 2 * y1 + 2 * (1 - t) * t * my + t * t * y2) for t in [i / 30 for i in range(31)]]
    d.line(arc, fill=60, width=1)
for x, y in pts:
    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=MID); d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=HI)
im.save(f'{OUT}/cover.png')

# Map: markers by kind; hollow for closed, historic or moved sites; ring around Downtown Brooklyn.
im, d = new(); outlines(d, AX, 2)
def mark(kind, x, y, hollow):
    r = 8; f = None if hollow else HI; o = HI if not hollow else MID
    if kind == 'institution': d.rectangle([x - r, y - r, x + r, y + r], fill=f, outline=o, width=2)
    elif kind == 'school': d.polygon([(x, y - r - 2), (x - r, y + r), (x + r, y + r)], fill=f, outline=o)
    elif kind == 'hackerspace': d.ellipse([x - r, y - r, x + r, y + r], fill=f, outline=o, width=2)
    elif kind == 'gallery': d.polygon([(x, y - r - 2), (x + r + 2, y), (x, y + r + 2), (x - r - 2, y)], fill=f, outline=o)
    else:
        d.line([x - r, y, x + r, y], fill=o, width=4); d.line([x, y - r, x, y + r], fill=o, width=4)
cx, cy = P(-73.985, 40.690); d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], outline=HI, width=2)
for v in D['venues']:
    lat, lon = v['latlon']
    if not (LAT0 < lat < LAT1 and LON0 < lon < LON1): continue
    x, y = P(lon, lat); mark(v['kind'], x, y, v['status'] in ('closed', 'historic', 'moved'))
im.save(f'{OUT}/map.png')

# Tools: active authors per year, 2012-2026.
im, d = new(); G = D['git']
def X(y): return 60 + (W - 100) * (y - 2012) / 14
def Y(v): return H - 40 - (H - 80) * v / 140
d.line([60, H - 40, W - 30, H - 40], fill=AX, width=2); d.line([60, 30, 60, H - 40], fill=AX, width=2)
for y in range(2012, 2027, 2): d.line([X(y), H - 40, X(y), H - 32], fill=AX, width=2)
for v in (50, 100): d.line([54, Y(v), 60, Y(v)], fill=AX, width=2)
def series(names):
    out = {}
    for n in names:
        for y, r in G[n]['by_year'].items(): out[int(y)] = out.get(int(y), 0) + r['authors']
    return [(y, out.get(y, 0)) for y in range(2012, 2027) if y >= min(out)]
for names, col, w in [(['Processing 4'], DIM, 3), (['ml5.js (0.x)', 'ml5.js (1.x)'], DIM, 3), (['Hydra'], DIM, 2), (['Coding Train site'], 110, 3),
                      (['openFrameworks'], MID, 4), (['p5.js'], HI, 5)]:
    s = series(names); d.line([(X(y), Y(v)) for y, v in s], fill=col, width=w)
    for y, v in s: d.ellipse([X(y) - 3, Y(v) - 3, X(y) + 3, Y(v) + 3], fill=col)
im.save(f'{OUT}/tools.png')

# Lifespans (years from the organizations' own pages or the press cited in the article).
L = [('Howard Wise Gallery', 1960, 1970, None, False), ('EAI', 1971, 2026, None, True), ('The Kitchen', 1971, 2026, None, True),
     ('Harvestworks', 1977, 2026, None, True), ('The Thing', 1991, 2026, None, True), ('Rhizome', 1996, 2026, None, True),
     ('Eyebeam', 1998, 2026, 2014, True), ('bitforms', 2001, 2026, None, True), ('Death By Audio', 2007, 2014, None, False),
     ('NYC Resistor', 2008, 2026, None, True), ('Genspace', 2009, 2026, None, True), ('Babycastles', 2009, 2026, None, True),
     ('Recurse Center', 2011, 2026, None, True), ('Pioneer Works', 2012, 2026, None, True), ('SFPC', 2013, 2026, 2020, True),
     ('Transfer (Brooklyn)', 2013, 2019, None, False), ('NEW INC', 2014, 2026, None, True), ('Wonderville', 2019, 2026, None, True),
     ('Onassis ONX', 2020, 2026, None, True)]
im, d = new()
def LX(y): return 40 + (W - 70) * (y - 1958) / 70
for y in range(1960, 2030, 10): d.line([LX(y), 20, LX(y), H - 20], fill=40, width=1)
rh = (H - 50) / len(L)
for i, (n, a0, a1, lost, active) in enumerate(L):
    y = 25 + i * rh + rh / 2; col = HI if active else 120
    end = lost if lost else a1
    d.rectangle([LX(a0), y - rh * 0.32, LX(end + 1), y + rh * 0.32], fill=col)
    if lost: d.line([LX(lost + 1), y, LX(a1 + 1), y], fill=col, width=2)
im.save(f'{OUT}/lifespans.png')

# Rates: OpenAlex works per year, each phrase scaled to its own peak.
im, d = new(); OA = D['openalex']['counts']
def RX(y): return 60 + (W - 100) * (y - 2005) / 20
def RY(v): return H - 40 - (H - 80) * v
d.line([60, H - 40, W - 30, H - 40], fill=AX, width=2); d.line([60, 30, 60, H - 40], fill=AX, width=2)
for y in range(2005, 2026, 5): d.line([RX(y), H - 40, RX(y), H - 32], fill=AX, width=2)
for p, col, w in [('net art', DIM, 3), ('creative coding', 100, 3), ('live coding', 100, 3), ('hackerspace', MID, 4), ('makerspace', HI, 5)]:
    c = OA[p]; m = max(c.values())
    d.line([(RX(y), RY(c.get(str(y), 0) / m)) for y in range(2005, 2026)], fill=col, width=w)
im.save(f'{OUT}/rates.png')
print('figures written')
