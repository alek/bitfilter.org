# Figures for article 17 (decision models): python3 scripts/art17.py issues/17/images
# Greyscale, no text. Data figures read scripts/dec_data.json (dec17.py).
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'dec_data.json')))
M = D['models']
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
def dashed(d, p0, p1, c=DIM, step=10):
    (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0); n = int(L // step)
    for i in range(n):
        t0, t1 = i / n, (i + .35) / n
        d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0), (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)], fill=c, width=4)

# Cover: a spread of bars of different heights on the left that funnels into one bright bar on the right,
# with a horizontal threshold line.
random.seed(17); im, d = new()
for i in range(18):
    hgt = random.choice([30, 60, 90, 140, 200]); x = 40 + i * 18
    d.rectangle([x, 400 - hgt, x + 10, 400], fill=MID if hgt < 140 else HI)
for i in range(18):
    d.line([(40 + i * 18 + 5, 410), (560, 250)], fill=DIM, width=3)
d.rectangle([560, 60, 620, 400], fill=HI)
dashed(d, (20, 150), (700, 150), MID)
im.save(f'{OUT}/cover.png')

# Depth: left, a fixed stack of layers over a wide input with one output; right, the stack repeated along a chain.
im, d = new()
for k in range(6): d.rectangle([40, 360 - k * 40, 300, 390 - k * 40], outline=MID, width=5)
for i in range(13): d.rectangle([40 + i * 20, 410, 52 + i * 20, 430], fill=HI)
d.rectangle([160, 80, 180, 100], fill=HI)
for j in range(6):
    x = 380 + j * 52
    for k in range(6): d.rectangle([x, 360 - k * 40, x + 40, 390 - k * 40], outline=MID if j % 2 == 0 else DIM + 40, width=4)
    d.rectangle([x + 12, 80, x + 28, 96], fill=HI)
    if j < 5: d.line([(x + 28, 88), (x + 52, 88), (x + 52 + 12, 400)], fill=DIM + 30, width=4)
im.save(f'{OUT}/depth.png')

# Goodhart: proxy score rising monotonically (bright) and true quality d(a - b d) rising, peaking and falling (outline);
# dashed vertical line at the peak. Schematic shape, not fitted to data.
im, d = new()
x0, x1, yb, yt = 60, 680, 430, 50
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
xs = [i / 200 for i in range(201)]
proxy = [(x0 + t * (x1 - x0), yb - (0.9 * t ** 0.8) * (yb - yt)) for t in xs]
gold = [(x0 + t * (x1 - x0), yb - (2.4 * t * (1 - 0.95 * t)) * 0.62 * (yb - yt)) for t in xs]
d.line(proxy, fill=HI, width=5)
for i in range(0, len(gold) - 1, 2): d.line([gold[i], gold[i + 1]], fill=MID, width=5)
pk = max(range(len(gold)), key=lambda i: yb - gold[i][1])
dashed(d, (gold[pk][0], yb), (gold[pk][0], yt), DIM + 30)
im.save(f'{OUT}/goodhart.png')

# Reliability: one panel per model; diagonal dashed; squares at (confidence, accuracy) for each bin of the
# first-wording yes/no readout (bright, area by count) and of verbalised confidence (outlined).
names = [m for m in M if 'boolq' in M[m]]
im, d = new()
pw = 200; gap = (W - 3 * pw) / 4
for j, m in enumerate(names[:3]):
    px, py = gap + j * (pw + gap), 120
    d.rectangle([px, py, px + pw, py + pw], outline=AX, width=4)
    dashed(d, (px, py + pw), (px + pw, py), AX)
    tot = sum(b[1] for b in M[m]['boolq']['t0']['bins'])
    for _, n, c, acc in M[m]['boolq']['t0']['bins']:
        r = 3 + 14 * math.sqrt(n / tot); cx, cy = px + c * pw, py + pw - acc * pw
        d.rectangle([cx - r, cy - r, cx + r, cy + r], fill=HI)
    if 'verbal' in M[m] and M[m]['verbal'].get('bins'):
        vb = M[m]['verbal']['bins']; tv = sum(b[1] for b in vb)
        for _, n, c, acc in vb:
            r = 3 + 14 * math.sqrt(n / tv); cx, cy = px + c * pw, py + pw - acc * pw
            d.rectangle([cx - r, cy - r, cx + r, cy + r], outline=MID, width=5)
im.save(f'{OUT}/reliability.png')

# Letters: for each model, four bars for how often A, B, C, D was chosen across all rotations (the true answer is
# spread evenly over the letters by construction); dashed line at 25%.
names = [m for m in M if 'arc' in M[m]]
im, d = new()
x0, x1, yb, yt = 60, 680, 430, 50; top = .6
d.line([(x0, yb), (x1, yb)], fill=AX, width=4)
dashed(d, (x0, yb - .25 / top * (yb - yt)), (x1, yb - .25 / top * (yb - yt)), MID)
gw = (x1 - x0) / max(1, len(names))
for j, m in enumerate(names):
    for k, v in enumerate(M[m]['arc']['letters']):
        bx = x0 + j * gw + 30 + k * (gw - 60) / 4
        d.rectangle([bx + 4, yb - v / top * (yb - yt), bx + (gw - 60) / 4 - 4, yb], fill=HI if k == 0 else MID)
im.save(f'{OUT}/letters.png')

# Coverage: error rate among accepted answers vs share of answers accepted, accepting the most confident first,
# for the yes/no readout of each model (from the confidence bins). Dashed line at the overall error rate of the best.
im, d = new()
x0, x1, yb, yt = 60, 680, 430, 50; top = .5
d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
for g in (.1, .2, .3, .4): dashed(d, (x0, yb - g / top * (yb - yt)), (x1, yb - g / top * (yb - yt)), AX)
names = [m for m in M if 'boolq' in M[m]]
for j, m in enumerate(names):
    bins = sorted(M[m]['boolq']['t0']['bins'], key=lambda b: -b[2]); tot = sum(b[1] for b in bins)
    pts = []; n = 0; wrong = 0
    for _, k, c, acc in bins:
        n += k; wrong += k * (1 - acc); pts.append((x0 + n / tot * (x1 - x0), yb - (wrong / n) / top * (yb - yt)))
    c = HI if j == len(names) - 1 else (MID if j == 1 else DIM + 40)
    d.line([(x0, pts[0][1])] + pts, fill=c, width=4)
    for p in pts: d.rectangle([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=c)
im.save(f'{OUT}/coverage.png')
print('ok')
