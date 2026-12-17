# Figures for article 5.05: python3 scripts/art65.py issues/5/articles/05/images
# Grayscale, no text (captions carry the labels). Data from scripts/demo65_out.json (scripts/demo65.py).
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo65_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 60, 170, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: a fleet of 48 x 30 machines as small squares. Most are steady; a few are dark (fail-stop), some
# flicker at half brightness (gray, fail-slow), and one horizontal band (a cell) is drained to black after
# a bad change, while its neighbors are untouched: blast radius, drawn.
random.seed(65)
im, d = new(8)
cols, rows, s, g = 48, 30, 11, 3
x0 = (W - cols * (s + g)) // 2; y0 = (H - rows * (s + g)) // 2
for r in range(rows):
    for c in range(cols):
        v = 150 + random.randint(-12, 12)
        u = random.random()
        if 12 <= r < 18 and c >= 18: v = 14                     # the drained cell
        elif u < 0.012: v = 30                                    # fail-stop
        elif u < 0.05: v = 85 + random.randint(-15, 15)           # gray / fail-slow
        elif u < 0.055: v = 250                                   # hot spot
        x, y = x0 + c * (s + g), y0 + r * (s + g)
        d.rectangle([x, y, x + s, y + s], fill=v)
for c in range(18, cols):                                          # the cell boundary
    x = x0 + c * (s + g)
    d.line([x, y0 + 12 * (s + g) - 2, x + s + g, y0 + 12 * (s + g) - 2], fill=200)
    d.line([x, y0 + 18 * (s + g) - 2, x + s + g, y0 + 18 * (s + g) - 2], fill=200)
im.save(f'{OUT}/cover.png')

# Retry storm: share of user requests that succeed, by arrival time, for five policies (one row each,
# top to bottom in the order of the caption). The spike interval is a dim band.
st = D['storm']; P = st['policies']; names = list(P)
im, d = new()
x0, x1 = 30, W - 20
n = len(P[names[0]]['success'])
def X(i): return x0 + (x1 - x0) * i / (n - 1)
band = H / len(names)
s0, s1 = st['spike_ticks']
for k, name in enumerate(names):
    top = k * band + 14; bot = (k + 1) * band - 14
    d.rectangle([x0 + (x1 - x0) * s0 / st['ticks'], top - 6, x0 + (x1 - x0) * s1 / st['ticks'], bot + 6], fill=34)
    d.line([x0, bot, x1, bot], fill=DIM); d.line([x0, top, x1, top], fill=24)
    pts = [(X(i), bot - (bot - top) * v) for i, v in enumerate(P[name]['success'])]
    d.line(pts, fill=HI, width=3)
im.save(f'{OUT}/storm.png')

# Hedging: complementary CDF of latency, log y (gridlines at 1e-1 ... 1e-4), x from 0 to 400 ms.
hd = D['hedge']['ccdf']
im, d = new()
x0, x1, y0, y1 = 40, W - 20, 20, H - 30
def XX(ms): return x0 + (x1 - x0) * ms / 400
def YY(p): p = max(p, 1e-5); return y0 + (y1 - y0) * (-math.log10(p)) / 5
for e in range(0, 6): d.line([x0, YY(10 ** -e), x1, YY(10 ** -e)], fill=30)
for ms in range(0, 401, 100): d.line([XX(ms), y0, XX(ms), y1], fill=30)
for key, col, wdt in (('fan', DIM, 2), ('single', MID, 3), ('hedged_c', 120, 2), ('hedged', HI, 4)):
    pts = [(XX(x), YY(p)) for x, p in zip(hd['x'], hd[key]) if p > 0]
    if len(pts) > 1: d.line(pts, fill=col, width=wdt)
im.save(f'{OUT}/hedge.png')

# Shuffle sharding: 10,000 customers as dots, 100 x 100. Bright: shares no worker with the poisonous
# customer; mid: shares one; dim: shares two or more. In plain sharding 4% (a whole row band) would be dark.
sh = D['shuffle']; hist = sh['hist']
im, d = new()
cells = [0] * hist[0] + [1] * hist[1] + [2] * sum(hist[2:])
random.shuffle(cells)
for i, v in enumerate(cells):
    r, c = divmod(i, 100)
    x, y = 140 + c * 4.4, 20 + r * 4.4
    d.rectangle([x, y, x + 3, y + 3], fill=(205, 105, 40)[v])
im.save(f'{OUT}/shuffle.png')
print('figures written to', OUT)
