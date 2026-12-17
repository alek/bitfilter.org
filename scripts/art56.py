# Figures for article 4.08: python3 scripts/art56.py issues/4/articles/08/images
# Greyscale, no text. Data from scripts/demo56_out.json (the abundance figure is model-based; the bids are one local model's replies).
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo56_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# Cover: an auction ladder meeting a flood. Left, a few bright human-made items climb a ladder of bids;
# right, a dense field of identical small marks (free supply) presses against a narrow gate.
random.seed(56)
im, d = new()
for i in range(9):  # ladder of bids
    y = H - 50 - i * 44
    d.line([60, y, 60 + 30 + i * 22, y], fill=AX if i < 8 else HI, width=3)
for _ in range(2600):  # abundance
    x, y = random.uniform(380, 700), random.uniform(30, 450)
    d.rectangle([x, y, x + 3, y + 3], fill=DIM)
gx = 360
d.line([gx, 20, gx, 210], fill=AX, width=4); d.line([gx, 270, gx, 460], fill=AX, width=4)
for k in range(14):  # what gets through the gate
    y = 222 + k * 3.2; x = gx - 30 - k * 14
    d.rectangle([x, y, x + 6, y + 6], fill=HI if k % 4 == 0 else MID)
im.save(f'{OUT}/cover.png')

# Abundance: human share of attention against the number of free AI items (log axis, 0 plotted at the left edge).
A = D['abundance']; Ms = A['ai_items']
im, d = new()
def ax_(m): return 60 + (W - 100) * (0 if m == 0 else (math.log10(m) - 2) / (math.log10(30000) - 2) * 0.9 + 0.1)
def ay(s): return H - 50 - (H - 100) * s
d.line([60, H - 50, W - 40, H - 50], fill=AX, width=1); d.line([60, 50, 60, H - 50], fill=AX, width=1)
for m in Ms: d.line([ax_(m), H - 50, ax_(m), H - 44], fill=AX)
styles = {'random': (DIM, 2), 'noisy signal (sd 0.30)': (MID, 1), 'noisy signal (sd 0.10)': (MID, 2),
          'precise signal (sd 0.02)': (HI, 3), 'gameable signal (sd 0.10, AI +0.15)': (AX, 1)}
for tau, dash in (('0.05', False), ('0.15', True)):
    for name, rows in A['results'][tau].items():
        col, w = styles[name]
        pts = [(ax_(r['ai_items']), ay(r['human_attention_share'])) for r in rows]
        if dash:
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                for t in range(0, 20, 2):
                    a0, a1 = t / 20, (t + 1) / 20
                    d.line([x0 + (x1 - x0) * a0, y0 + (y1 - y0) * a0, x0 + (x1 - x0) * a1, y0 + (y1 - y0) * a1], fill=col, width=w)
        else:
            d.line(pts, fill=col, width=w)
        for x, y in pts: d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=col)
im.save(f'{OUT}/abundance.png')

# Bids: value (x) against bid (y) for five descriptions of the auction; diagonal = truthful, lower line = 0.8 x value.
R = D['auction']['results']
im, d = new()
def bx(v): return 60 + (W - 100) * v / 100
def by(b): return H - 50 - (H - 100) * min(max(b, 0), 100) / 100
d.line([bx(0), by(0), bx(100), by(100)], fill=AX, width=1)
d.line([bx(0), by(0), bx(100), by(80)], fill=DIM, width=1)
d.line([60, H - 50, W - 40, H - 50], fill=AX); d.line([60, 50, 60, H - 50], fill=AX)
marks = {'second-price': ('o', HI), 'first-price': ('x', MID), 'ascending clock': ('s', MID),
         'proxy (eBay-style)': ('d', HI), 'proxy, neutral wording': ('t', AX)}
for fmt, rows in R.items():
    kind, col = marks[fmt]
    for r in rows:
        if r['bid'] is None: continue
        x, y = bx(r['value']) + {'o': -4, 'x': 4, 's': 0, 'd': -2, 't': 2}[kind], by(r['bid'])
        if kind == 'o': d.ellipse([x - 6, y - 6, x + 6, y + 6], outline=col, width=2)
        elif kind == 'x': d.line([x - 5, y - 5, x + 5, y + 5], fill=col, width=2); d.line([x - 5, y + 5, x + 5, y - 5], fill=col, width=2)
        elif kind == 's': d.rectangle([x - 5, y - 5, x + 5, y + 5], outline=col, width=2)
        elif kind == 'd': d.polygon([(x, y - 6), (x + 6, y), (x, y + 6), (x - 6, y)], fill=col)
        else: d.polygon([(x, y - 6), (x + 6, y + 5), (x - 6, y + 5)], outline=col)
im.save(f'{OUT}/bids.png')

# Rates: works per million OpenAlex works, 2018-2026, one line per phrase (log scale).
O = D['openalex']; base = O['all_works_by_year']; yrs = list(range(2018, 2027))
im, d = new()
def rx(y): return 60 + (W - 100) * (y - 2018) / 8
vals = {p['label']: [1e6 * p['by_year'].get(str(y), 0) / base[str(y)] for y in yrs] for p in O['phrases']}
lo, hi = math.log10(0.05), math.log10(max(max(v) for v in vals.values()) * 1.3)
def ry(v): return H - 50 - (H - 100) * (math.log10(max(v, 0.05)) - lo) / (hi - lo)
d.line([60, H - 50, W - 40, H - 50], fill=AX); d.line([60, 50, 60, H - 50], fill=AX)
for y in yrs: d.line([rx(y), H - 50, rx(y), H - 44], fill=AX)
new_ = {'Mechanism design with LLMs', 'LLM agents in auctions or negotiation', 'Generative AI and creator or freelance markets', 'Algorithmic collusion'}
for lab, v in vals.items():
    col, w = (HI, 3) if lab in new_ else (DIM, 2)
    pts = [(rx(y), ry(x)) for y, x in zip(yrs, v) if x > 0]
    if len(pts) > 1: d.line(pts, fill=col, width=w)
    for p in pts: d.ellipse([p[0] - 2, p[1] - 2, p[0] + 2, p[1] + 2], fill=col)
im.save(f'{OUT}/rates.png')
print('ok')
