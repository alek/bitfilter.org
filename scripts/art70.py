# Figures for article 5.10: python3 scripts/art70.py issues/5/articles/10/images
# Greyscale, no text, like the other bitfilter figures; captions carry the labels.
# Data: scripts/demo70_out.json (scripts/demo70.py) and scripts/demo70_geo/venues_geo.json (scripts/demo70_geo.py);
# boundaries: NYC Department of City Planning borough boundaries and 2020 Neighborhood Tabulation Areas (NYC Open Data).
import os, sys, json, math, random, collections
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f'{HERE}/demo70_out.json'))
GEO = json.load(open(f'{HERE}/demo70_geo/venues_geo.json')) if os.path.exists(f'{HERE}/demo70_geo/venues_geo.json') else []
BOR = json.load(open(f'{HERE}/demo70_geo/boroughs.geojson'))['features']
NTA = json.load(open(f'{HERE}/demo70_geo/nta.geojson'))['features']
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 60, 170, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
YEARS = ['2021', '2022', '2023', '2024', '2025', '2026']

# ---------- maps ----------
def proj(box):
    lon0, lat0, lon1, lat1 = box
    k = math.cos(math.radians((lat0 + lat1) / 2))
    sx = (W - 40) / ((lon1 - lon0) * k); sy = (H - 40) / (lat1 - lat0); s = min(sx, sy)
    ox = (W - (lon1 - lon0) * k * s) / 2; oy = (H - (lat1 - lat0) * s) / 2
    return lambda lon, lat: (ox + (lon - lon0) * k * s, H - oy - (lat - lat0) * s)
def rings(f):
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for p in polys:
        for r in p: yield r
LN = {v['name']: v['n'] for v in D['venues']}
PTS = [(g['lon'], g['lat'], LN.get(g['name'], 1), g['name']) for g in GEO if g.get('status') == 'ok']
APX = [(g['lon'], g['lat'], LN.get(g['name'], 1), g['name']) for g in GEO if g.get('status') == 'approx']
def draw_map(box, fname, rscale, nta=True, land=22):
    im, d = new(); P = proj(box)
    for f in BOR:
        for r in rings(f):
            d.polygon([P(x, y) for x, y in r], fill=land)
    if nta:
        for f in NTA:
            for r in rings(f): d.line([P(x, y) for x, y in r] + [P(*r[0])], fill=40, width=1)
    for f in BOR:
        for r in rings(f): d.line([P(x, y) for x, y in r] + [P(*r[0])], fill=95, width=1)
    random.seed(7)
    for lon, lat, n, _ in sorted(APX, key=lambda t: -t[2]):
        x, y = P(lon, lat); x += random.uniform(-6, 6); y += random.uniform(-6, 6); r = max(1.6, rscale * math.sqrt(n))
        d.ellipse([x - r, y - r, x + r, y + r], outline=200, width=1)
    for lon, lat, n, _ in sorted(PTS, key=lambda t: -t[2]):
        x, y = P(lon, lat); r = max(1.6, rscale * math.sqrt(n))
        d.ellipse([x - r, y - r, x + r, y + r], fill=min(250, 140 + 4 * n), outline=0)
    im.save(f'{OUT}/{fname}.png')
draw_map((-74.26, 40.49, -73.70, 40.92), 'map', 1.2, nta=False)
draw_map((-74.03, 40.64, -73.87, 40.745), 'core', 1.9)

# Cover: venue points of the whole archive as a field of light on black, unlabelled, slightly blurred,
# with the five borough outlines barely visible.
im, d = new(4); P = proj((-74.05, 40.60, -73.84, 40.78))
for f in BOR:
    for r in rings(f): d.line([P(x, y) for x, y in r] + [P(*r[0])], fill=28, width=1)
random.seed(70)
for lon, lat, n, _ in PTS:
    x, y = P(lon, lat)
    for i in range(min(n, 60)):
        a = random.uniform(0, 2 * math.pi); rr = random.gauss(0, 2.2 + 0.5 * math.sqrt(n))
        xx, yy = x + rr * math.cos(a), y + rr * math.sin(a)
        d.ellipse([xx - 0.9, yy - 0.9, xx + 0.9, yy + 0.9], fill=min(255, 150 + 3 * n))
im = im.filter(ImageFilter.GaussianBlur(0.5)); im.save(f'{OUT}/cover.png')

# ---------- bars ----------
def bars(fname, series, ymax=None, groups=None):
    """series: list of lists (one bar group per x); bars drawn side by side, shades from light to dark."""
    im, d = new()
    n = len(series); k = len(series[0]); ymax = ymax or max(max(s) for s in series) or 1
    base = H - 40; top = 30; gw = (W - 80) / n; bw = gw * 0.8 / k
    d.line([40, base, W - 30, base], fill=AX)
    shades = [HI, MID, 110, 80][:k]
    for i, s in enumerate(series):
        for j, v in enumerate(s):
            x0 = 40 + i * gw + gw * 0.1 + j * bw; h = (base - top) * v / ymax
            d.rectangle([x0, base - h, x0 + bw - 2, base], fill=shades[j])
    im.save(f'{OUT}/{fname}.png')
BY = D['by_year']
bars('volume', [[BY[y]['listings'], BY[y]['venues'] * 3, BY[y]['new'] * 3] for y in YEARS])

# Borough shares per year as stacked columns: Brooklyn (light), Queens, Manhattan (dark).
im, d = new(); base = H - 40; top = 30; gw = (W - 80) / len(YEARS)
for i, y in enumerate(YEARS):
    b = BY[y]['borough']; acc = 0
    for name, sh in [('Brooklyn', HI), ('Queens', MID), ('Manhattan', 90), ('Bronx', 50), ('Upstate NY', 30)]:
        v = b.get(name, 0); h = (base - top) * v
        x0 = 40 + i * gw + gw * 0.15
        d.rectangle([x0, base - acc - h, x0 + gw * 0.7, base - acc], fill=sh); acc += h
im.save(f'{OUT}/boroughs.png')

# Rank-size: listings per venue, log-log.
im, d = new(); c = D['concentration']['counts']; base = H - 40; left = 50
mx = math.log10(len(c)); my = math.log10(c[0])
d.line([left, base, W - 30, base], fill=AX); d.line([left, base, left, 30], fill=AX)
for gx in [1, 10, 100]:
    x = left + (W - 80 - left) * math.log10(gx) / mx; d.line([x, base, x, base + 6], fill=AX)
for gy in [1, 10, 100]:
    y = base - (base - 30) * math.log10(gy) / my; d.line([left - 6, y, left, y], fill=AX)
for i, n in enumerate(c):
    x = left + (W - 80 - left) * math.log10(i + 1) / mx; y = base - (base - 30) * math.log10(n) / my
    d.ellipse([x - 2.2, y - 2.2, x + 2.2, y + 2.2], fill=HI)
im.save(f'{OUT}/ranksize.png')

# Week and clock: left panel weekdays Mon..Sun, right panel start hour 12..2 (wrap).
im, d = new(); base = H - 40; top = 40
dow = D['dow']; days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; m1 = max(dow.values())
for i, dd in enumerate(days):
    x0 = 40 + i * 42; h = (base - top) * dow.get(dd, 0) / m1
    d.rectangle([x0, base - h, x0 + 32, base], fill=HI if dd in ('Fri', 'Sat') else MID)
hr = {int(k): v for k, v in D['hour'].items()}; hours = list(range(12, 24)) + [0, 1, 2]; m2 = max(hr.values())
for i, hh in enumerate(hours):
    x0 = 360 + i * 22; h = (base - top) * hr.get(hh, 0) / m2
    d.rectangle([x0, base - h, x0 + 16, base], fill=HI if hh in (19, 20) else (MID if hh >= 22 or hh < 3 else 110))
d.line([30, base, 335, base], fill=AX); d.line([352, base, W - 20, base], fill=AX)
im.save(f'{OUT}/clock.png')

# Media: embeds per year, Bandcamp / SoundCloud / Instagram / YouTube.
E = collections.defaultdict(dict)
for k, v in D['embeds'].items():
    y, n = k.split('|'); E[n][y] = v
bars('embeds', [[E['Bandcamp'].get(y, 0), E['SoundCloud'].get(y, 0), E['Instagram'].get(y, 0), E['YouTube'].get(y, 0)] for y in YEARS])

# Ticket platforms: ra.co, dice.fm, eventbrite, everything else, per year.
T = collections.defaultdict(collections.Counter)
for k, v in D['tickets'].items():
    y, dom = k.split('|')
    g = 'ra' if 'ra.co' in dom else 'dice' if 'dice' in dom else 'eventbrite' if 'eventbrite' in dom else 'other'
    T[y][g] += v
bars('tickets', [[T[y]['ra'], T[y]['dice'], T[y]['eventbrite'], T[y]['other']] for y in YEARS])

# Prices: histogram of the lowest listed paid price, 2023-2026 pooled, $0-$80 in $5 bins, free shown as the first bar.
pr = [p for y in ['2023', '2024', '2025', '2026'] for p in BY[y]['paid_prices']]
free = sum(round(BY[y]['free_share'] * BY[y]['listings']) for y in ['2023', '2024', '2025', '2026'])
bins = [0] * 17
for p in pr: bins[min(16, int(p // 5))] += 1
im, d = new(); base = H - 40; top = 30; vals = [free] + bins; m = max(vals); bw = (W - 80) / len(vals)
for i, v in enumerate(vals):
    x0 = 40 + i * bw; h = (base - top) * v / m
    d.rectangle([x0 + 2, base - h, x0 + bw - 3, base], fill=HI if i == 0 else MID)
d.line([40, base, W - 30, base], fill=AX)
im.save(f'{OUT}/prices.png')

# Genre shares per year (lines): jazz/improv, dance/DJ, experimental/electronic, Caribbean/African/Latin.
im, d = new(); base = H - 40; top = 30
for g, shade, wd in [('jazz/improv', HI, 3), ('dance/DJ', MID, 3), ('experimental/electronic', 110, 2), ('Caribbean/African/Latin', 80, 2)]:
    pts = [(60 + i * (W - 120) / (len(YEARS) - 1), base - (base - top) * BY[y]['tags'].get(g, 0) / 0.6) for i, y in enumerate(YEARS)]
    d.line(pts, fill=shade, width=wd)
    for x, y in pts: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=shade)
d.line([40, base, W - 30, base], fill=AX)
im.save(f'{OUT}/genres.png')

# Cohorts: share of venues first listed in a year (2+ listings overall) that are listed again in later years.
im, d = new(); base = H - 40; top = 30; C = D['cohorts']; ys = ['2023', '2024', '2025', '2026']
for fy, shade in [('2021', 80), ('2022', 110), ('2023', HI), ('2024', MID), ('2025', 140)]:
    if fy not in C: continue
    pts = [(80 + i * (W - 160) / 3, base - (base - top) * C[fy][y]) for i, y in enumerate(ys) if y >= fy]
    if len(pts) > 1: d.line(pts, fill=shade, width=3)
    for x, y in pts: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=shade)
d.line([40, base, W - 30, base], fill=AX)
im.save(f'{OUT}/cohorts.png')

# Vocabulary per 10,000 words read, per year: musicking, DIY, residency, Highest Recommendation.
words = {y: D['posts_by_year'][y]['words'] for y in YEARS}
im, d = new(); base = H - 40; top = 30
series = [('musicking', HI), ('DIY', MID), ('residency', 110), ('Highest Recommendation', 80)]
mx = max(D['vocab'][w][y] / words[y] * 1e4 for w, _ in series for y in YEARS)
for w, shade in series:
    pts = [(60 + i * (W - 120) / (len(YEARS) - 1), base - (base - top) * (D['vocab'][w][y] / words[y] * 1e4) / mx) for i, y in enumerate(YEARS)]
    d.line(pts, fill=shade, width=3)
    for x, y in pts: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=shade)
d.line([40, base, W - 30, base], fill=AX)
im.save(f'{OUT}/vocab.png')
print('figures', sorted(os.listdir(OUT)))
