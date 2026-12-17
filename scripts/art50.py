# Figures for article 4.02: python3 scripts/art50.py issues/4/articles/02/images
# Greyscale, no text. Data from scripts/demo50_out.json (measured) and the public Mooncake traces.
import os, sys, json, math, random, collections
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo50_out.json'))
MC = '/private/tmp/claude-501/-Users-alek-apps-bitfilter-zine/a2792fa4-57e1-4754-8710-9ae4565caaa5/scratchpad/mc50'
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# Cover: a dense field of faint points (questions), a few bright clusters (what the model knows),
# and a dark band across the middle where questions arrive and knowledge thins out.
random.seed(50)
im, d = new()
centers = [(140, 120), (560, 110), (600, 380), (180, 360), (380, 70)]
for _ in range(5200):
    x, y = random.random() * W, random.random() * H
    band = abs(y - 250) < 45 and 120 < x < 640
    if band and random.random() < 0.85: continue
    d.point((x, y), fill=DIM + random.randint(-25, 35))
for cx, cy in centers:
    for _ in range(420):
        r = abs(random.gauss(0, 34)); t = random.random() * 2 * math.pi
        x, y = cx + r * math.cos(t), cy + r * math.sin(t) * 0.8
        s = 1 if r > 20 else 2
        d.ellipse([x - s, y - s, x + s, y + s], fill=HI if r < 25 else MID)
for _ in range(90):  # questions inside the band: lone, bright, unanswered
    x, y = 130 + random.random() * 500, 215 + random.random() * 70
    d.ellipse([x - 2, y - 2, x + 2, y + 2], outline=HI)
im.save(f'{OUT}/cover.png')

# Rank-frequency of cache blocks, log-log.
im, d = new()
def counts(wl):
    R = [json.loads(l) for l in open(f'{MC}/{wl}_trace.jsonl')]
    if wl == 'toolagent': R = [r for r in R if r['hash_ids'][0] != 0]
    c = collections.Counter(b for r in R for b in r['hash_ids'])
    return sorted(c.values(), reverse=True)
x0, y0, x1, y1 = 50, 30, W - 30, H - 40
d.line([x0, y1, x1, y1], fill=AX, width=2); d.line([x0, y0, x0, y1], fill=AX, width=2)
for k in range(0, 6):  # decade ticks on x (ranks 1..1e5+)
    x = x0 + (x1 - x0) * k / 5.4; d.line([x, y1, x, y1 + 8], fill=AX, width=2)
for k in range(0, 5):
    y = y1 - (y1 - y0) * k / 4.2; d.line([x0 - 8, y, x0, y], fill=AX, width=2)
for wl, col, w in (('toolagent', MID, 5), ('conversation', HI, 3)):
    c = counts(wl); pts = []
    for i, n in enumerate(c):
        if i > 10 and i % max(1, i // 200): continue
        x = x0 + (x1 - x0) * math.log10(i + 1) / 5.4
        y = y1 - (y1 - y0) * math.log10(n) / 4.2
        pts.append((x, y))
    d.line(pts, fill=col, width=w)
im.save(f'{OUT}/blocks.png')

# Fragment probe accuracy by layer.
CF = D['cachefrag']; L = {int(k): v for k, v in CF['by_layer'].items()}; n = len(L)
im, d = new(); x0, y0, x1, y1 = 50, 30, W - 30, H - 40
lo, hi = 0.0, 0.75
Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
X = lambda l: x0 + (x1 - x0) * l / (n - 1)
d.line([x0, y1, x1, y1], fill=AX, width=2); d.line([x0, y0, x0, y1], fill=AX, width=2)
for l in range(n): d.line([X(l), y1, X(l), y1 + (8 if l % 4 == 0 else 4)], fill=AX, width=2)
for ref in (CF['chance'], CF['frag_tokens_bow'], CF['full_prompt_bow']):
    for xs in range(x0, x1, 16): d.line([xs, Y(ref), xs + 8, Y(ref)], fill=AX, width=2)
for key, col, w in (('noise1x', DIM + 30, 4), ('int4', MID, 4), ('kv', HI, 5)):
    pts = [(X(l), Y(L[l][key])) for l in range(n)]
    d.line(pts, fill=col, width=w)
    for p in pts: d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=col)
im.save(f'{OUT}/fragment.png')

# Demand against knowledge: x = log pageviews, y = consistency, color = correct.
PQ = D['popqa']['rows']
im, d = new(); x0, y0, x1, y1 = 50, 30, W - 30, H - 40
d.line([x0, y1, x1, y1], fill=AX, width=2); d.line([x0, y0, x0, y1], fill=AX, width=2)
lx = [math.log10(max(1, r['s_pop'])) for r in PQ]; a_, b_ = min(lx), max(lx)
for k in range(int(a_), int(b_) + 2):
    x = x0 + (x1 - x0) * (k - a_) / (b_ - a_ + 1e-9)
    if x0 <= x <= x1: d.line([x, y1, x, y1 + 8], fill=AX, width=2)
random.seed(1)
for r, v in sorted(zip(PQ, lx), key=lambda t: t[0]['correct']):
    x = x0 + 10 + (x1 - x0 - 20) * (v - a_) / (b_ - a_)
    y = y1 - 10 - (y1 - y0 - 20) * (r['consistency'] - 1 / 6) / (5 / 6) + random.uniform(-6, 6)
    s = 7
    if r['correct']: d.ellipse([x - s, y - s, x + s, y + s], fill=HI)
    else: d.ellipse([x - s, y - s, x + s, y + s], fill=DIM + 40, outline=MID)
im.save(f'{OUT}/popqa.png')

# OpenAlex counts, each series scaled to its maximum, stacked as ridges.
OA = D['openalex']
order = ['Google Trends', 'Chatbot usage logs', 'KV cache', 'Prefix or prompt caching', 'Embedding or prompt inversion', 'Generative engine optimization']
im, d = new(); years = list(range(2019, 2027))
for i, name in enumerate(order):
    s = OA[name]; mx = max(s.values())
    base = 110 + i * 62; col = [AX, DIM + 40, MID - 20, MID, MID + 30, HI][i]
    pts = [(60 + (W - 120) * k / 7, base - 90 * s.get(str(y), 0) / mx) for k, y in enumerate(years)]
    poly = [(60, base)] + pts + [(W - 60, base)]
    d.polygon(poly, fill=BG)
    d.line(pts, fill=col, width=4 if i == 0 else 3)
    d.line([60, base, W - 60, base], fill=DIM, width=1)
im.save(f'{OUT}/counts.png')
print('ok')
