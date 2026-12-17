# Figures for article 4.05: python3 scripts/art53.py issues/4/articles/05/images
# Greyscale, no text. The map is schematic: a hand-drawn approximate shoreline and approximate public addresses, not survey data.
# The charts use scripts/demo53_out.json (OpenAlex counts).
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo53_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# --- schematic geography (lat, lon), approximate ---
MANHATTAN = [(40.7003, -74.0146), (40.7090, -74.0185), (40.7280, -74.0110), (40.7480, -74.0090), (40.7620, -74.0000), (40.7800, -73.9880),
             (40.8000, -73.9730), (40.8200, -73.9600), (40.8380, -73.9500), (40.8560, -73.9400), (40.8720, -73.9300), (40.8790, -73.9260),
             (40.8740, -73.9100), (40.8350, -73.9340), (40.8100, -73.9330), (40.7950, -73.9280), (40.7760, -73.9430), (40.7580, -73.9590),
             (40.7420, -73.9720), (40.7280, -73.9710), (40.7120, -73.9770), (40.7060, -73.9990)]
ROOSEVELT = [(40.7500, -73.9620), (40.7720, -73.9420), (40.7735, -73.9405), (40.7515, -73.9590)]
BROOKLYN_QUEENS = [(40.6600, -74.0300), (40.6950, -74.0000), (40.7020, -73.9900), (40.7040, -73.9750), (40.7250, -73.9620), (40.7420, -73.9590),
                   (40.7560, -73.9450), (40.7700, -73.9330), (40.7800, -73.9200), (40.8000, -73.9000), (40.8000, -73.8600), (40.6600, -73.8600)]
NEW_JERSEY = [(40.6900, -74.0600), (40.7100, -74.0330), (40.7400, -74.0270), (40.7700, -74.0150), (40.8000, -73.9950), (40.8400, -73.9700),
              (40.8800, -73.9450), (40.8800, -74.0600)]
UNI = {'NYU': (40.7354, -73.9945), 'Columbia': (40.8094, -73.9600), 'Columbia Manhattanville': (40.8172, -73.9580), 'Cornell Tech': (40.7558, -73.9563),
       'Flatiron Institute': (40.7397, -73.9917), 'NYU Tandon': (40.6942, -73.9866), 'CUNY Graduate Center': (40.7486, -73.9838)}
LAB = {'Google': (40.7414, -74.0033), 'Meta': (40.7306, -73.9915), 'MSR NYC': (40.7253, -73.9961), 'OpenAI': (40.7243, -73.9957), 'Bloomberg': (40.7616, -73.9680)}
STARTUP = {'Hugging Face': (40.7040, -73.9870), 'Radical AI': (40.7000, -73.9700), 'Recurse Center': (40.6913, -73.9852), 'EvolutionaryScale': (40.7356, -73.9883),
           'Two Sigma': (40.7238, -74.0047), 'D. E. Shaw Research': (40.7568, -73.9838)}
MED = {'Mount Sinai': (40.7900, -73.9526), 'NYU Langone': (40.7420, -73.9740), 'Weill Cornell and MSK': (40.7644, -73.9550), 'NY Genome Center': (40.7230, -74.0050)}
# local km, rotated so Manhattan's axis (about 29 degrees east of north) points to +x
LAT0, LON0 = 40.76, -73.97; ANG = math.radians(29)
def km(p):
    lat, lon = p; x = (lon - LON0) * 111.32 * math.cos(math.radians(LAT0)); y = (lat - LAT0) * 110.57
    # rotate: along-axis component becomes x, cross-axis becomes y (screen y down)
    u = x * math.sin(ANG) + y * math.cos(ANG); v = x * math.cos(ANG) - y * math.sin(ANG)
    return u, v
U0, U1, V0, V1 = -6.6, 9.0, -4.6, 5.8
def P(p):
    u, v = km(p); return (40 + (W - 80) * (u - U0) / (U1 - U0), 30 + (H - 60) * (v - V0) / (V1 - V0))
def land(d, poly, fill): d.polygon([P(q) for q in poly], fill=fill)
def grid(d, poly):  # street grid hint inside Manhattan: lines across the island
    for t in range(-60, 100, 3):
        a = P((LAT0 + t * 0.0016, LON0 - 0.03)); b = P((LAT0 + t * 0.0016 - 0.012, LON0 + 0.02))
def draw_map(d, dots=True, big=1.0):
    land(d, NEW_JERSEY, 30); land(d, BROOKLYN_QUEENS, 30); land(d, MANHATTAN, 60); land(d, ROOSEVELT, 60)
    for poly in (MANHATTAN, ROOSEVELT, BROOKLYN_QUEENS, NEW_JERSEY): d.line([P(q) for q in poly] + [P(poly[0])], fill=DIM, width=2)
    # avenues: thin lines along the island axis, clipped roughly by drawing short segments in Manhattan only
    if not dots: return
    s = 7 * big
    for name, p in MED.items():
        x, y = P(p); d.rectangle([x - s, y - s, x + s, y + s], fill=MID)
    for name, p in STARTUP.items():
        x, y = P(p); d.ellipse([x - s, y - s, x + s, y + s], fill=MID)
    for name, p in LAB.items():
        x, y = P(p); d.ellipse([x - s - 2, y - s - 2, x + s + 2, y + s + 2], fill=HI)
    for name, p in UNI.items():
        x, y = P(p); d.rectangle([x - s - 2, y - s - 2, x + s + 2, y + s + 2], fill=HI)

im, d = new(); draw_map(d); im.save(f'{OUT}/map.png')

# Cover: the same geography, dots replaced by a glow of points around each site (no text).
random.seed(53)
im, d = new(); draw_map(d, dots=False)
sites = list(UNI.values()) + list(LAB.values()) + list(STARTUP.values()) + list(MED.values())
for p in sites:
    x, y = P(p)
    for _ in range(40):
        r = abs(random.gauss(0, 10)); t = random.uniform(0, 2 * math.pi)
        px, py = x + r * math.cos(t), y + r * math.sin(t); s = random.choice([1, 1, 2])
        d.ellipse([px - s, py - s, px + s, py + s], fill=HI if r < 8 else MID)
for p in list(UNI.values()) + list(LAB.values()):
    x, y = P(p); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=HI)
im.save(f'{OUT}/cover.png')

# Rates: AI papers per year, 2010-2025, log-free linear axis to 1,800.
im, d = new(); Y = D['years']; S = D['series']
def X(i): return 60 + (W - 100) * i / (len(Y) - 1)
def Yv(v): return H - 40 - (H - 80) * v / 1850
d.line([60, H - 40, W - 30, H - 40], fill=AX, width=2); d.line([60, 30, 60, H - 40], fill=AX, width=2)
for v in (500, 1000, 1500): d.line([55, Yv(v), 65, Yv(v)], fill=AX, width=2)
for i in range(0, len(Y), 5): d.line([X(i), H - 40, X(i), H - 33], fill=AX, width=2)
for n in ('Stanford', 'Carnegie Mellon', 'MIT', 'UC Berkeley'): d.line([(X(i), Yv(v)) for i, v in enumerate(S[n])], fill=DIM, width=2)
d.line([(X(i), Yv(v)) for i, v in enumerate(S['Cornell Tech'])], fill=MID, width=2)
d.line([(X(i), Yv(v)) for i, v in enumerate(S['Columbia'])], fill=HI, width=3)
d.line([(X(i), Yv(v)) for i, v in enumerate(S['NYU'])], fill=HI, width=5)
for n in ('NYU', 'Columbia'):
    x, y = X(len(Y) - 1), Yv(S[n][-1]); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=HI)
im.save(f'{OUT}/rates.png')

# Pairs: co-authorship per year 2012-2025; left half NYU, right half Columbia.
im, d = new(); PR = D['pairs']; i0 = Y.index(2012); n = len(Y) - i0
def panel(x0, x1, uni):
    def PX(i): return x0 + (x1 - x0) * i / (n - 1)
    def PY(v): return H - 40 - (H - 80) * v / 40
    d.line([x0, H - 40, x1, H - 40], fill=AX, width=2); d.line([x0, 30, x0, H - 40], fill=AX, width=2)
    for v in (10, 20, 30): d.line([x0 - 5, PY(v), x0 + 5, PY(v)], fill=AX, width=2)
    for lab, col, w in (('Google DeepMind', MID, 3), ('Google', AX, 3), ('Meta', HI, 4)):
        s = PR[f'{uni}|{lab}'][i0:]; d.line([(PX(i), PY(v)) for i, v in enumerate(s)], fill=col, width=w)
panel(60, W / 2 - 20, 'NYU'); panel(W / 2 + 30, W - 30, 'Columbia')
im.save(f'{OUT}/pairs.png')
print('ok')
