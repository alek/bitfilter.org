# Figures for article 15 (digital art since 2025): python3 scripts/art15.py issues/15/images
# Data charts read scripts/art_data.json (made by art15_data.py).
import json, os, sys, math, random
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
D = json.load(open(os.path.join(os.path.dirname(__file__), 'art_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
def dashed(d, y, x0, x1, c=DIM):
    for xx in range(int(x0), int(x1), 10): d.line([(xx, y), (xx + 3, y)], fill=c)

# Cover: many noisy samples collapsing toward one smooth mean shape. Left: scattered marks; right: a single
# soft disc, the average. A band of grey between them.
random.seed(15)
im, d = new()
for i in range(900):
    t = random.random() * .86; x = 40 + t * 640
    spread = 200 * (1 - t) ** 1.6 + 6
    y = 240 + random.gauss(0, 1) * spread * .55
    r = 2 + 6 * (1 - t) * random.random()
    c = HI if random.random() < .25 else MID
    d.ellipse([x - r, y - r, x + r, y + r], fill=c)
for k in range(60, 0, -1):
    v = int(HI * (1 - k / 60) ** .5)
    d.ellipse([600 - k, 240 - k, 600 + k, 240 + k], fill=v)
im.save(f'{OUT}/cover.png')

# Mean: the averaging critique drawn. A bell curve of outputs; the tails (dots) fade out over generations,
# drawn as five stacked curves, each narrower than the last (model collapse).
im, d = new()
for g in range(5):
    sd = 110 * (0.72 ** g); y0 = 20 + g * 88; amp = 60
    pts = [(x, y0 + 60 - amp * math.exp(-((x - 360) / sd) ** 2 / 2)) for x in range(30, 691, 3)]
    d.line(pts, fill=HI if g == 4 else MID, width=4 if g == 4 else 3)
    dashed(d, y0 + 62, 30, 690)
    random.seed(g)
    for i in range(70):
        x = random.gauss(360, sd)
        if 30 < x < 690: d.ellipse([x - 3, y0 + 66, x + 3, y0 + 72], fill=DIM + 60)
im.save(f'{OUT}/mean.png')

# Art Blocks: projects launched per year (bars) and tokens minted (bright line), 2020 to 2026.
Y = D['years']
im, d = new()
x0, x1, yb, yt = 60, 690, 440, 50
d.line([(x0, yb), (x1, yb)], fill=AX, width=2)
mp = max(y['projects'] for y in Y); mt = max(y['tokens'] for y in Y)
for g in range(100, mp + 1, 100): dashed(d, yb - g / mp * (yb - yt), x0, x1)
bw = (x1 - x0) / len(Y); pts = []
for i, y in enumerate(Y):
    bx = x0 + i * bw
    d.rectangle([bx + 14, yb - y['projects'] / mp * (yb - yt), bx + bw - 14, yb], fill=DIM + 30)
    pts.append((bx + bw / 2, yb - y['tokens'] / mt * (yb - yt)))
d.line(pts, fill=HI, width=5)
for x, y in pts: d.rectangle([x - 7, y - 7, x + 7, y + 7], fill=HI)
im.save(f'{OUT}/artblocks.png')

# Code length: median length of an Art Blocks project's script by launch year (bright bars) and the 90th
# percentile (outline), on a log scale from 1 KB to 400 KB.
im, d = new()
x0, x1, yb, yt = 60, 690, 440, 40
lg = lambda kb: yb - (math.log10(kb) - 0) / math.log10(400) * (yb - yt)
for g in (1, 10, 100): dashed(d, lg(g), x0, x1, MID)
for g in (3, 30, 300): dashed(d, lg(g), x0, x1, DIM)
d.line([(x0, yb), (x1, yb)], fill=AX, width=2)
for i, y in enumerate(Y):
    bx = x0 + i * bw
    d.rectangle([bx + 12, lg(y['script_kb_p90']), bx + bw - 12, yb], outline=MID, width=3)
    d.rectangle([bx + 24, lg(y['script_kb']), bx + bw - 24, yb], fill=HI)
im.save(f'{OUT}/code.png')

# Collectors: digital art's share of works in high-net-worth collections, 2024, 2025, 2026 (Art Basel and UBS
# surveys): 3%, 13%, 10%. And art NFT sales 2023 and 2024 ($613m, $213m) as outline bars on the right.
im, d = new()
yb, yt = 440, 50
d.line([(40, yb), (690, yb)], fill=AX, width=2)
for i, v in enumerate([3, 13, 10]):
    bx = 60 + i * 100; d.rectangle([bx, yb - v / 15 * (yb - yt), bx + 70, yb], fill=HI)
for x in range(400, 404): d.line([(x, 60), (x, yb)], fill=DIM)
for i, v in enumerate([613, 213]):
    bx = 450 + i * 110; d.rectangle([bx, yb - v / 700 * (yb - yt), bx + 80, yb], outline=MID, width=4)
im.save(f'{OUT}/market.png')

# Studio: share of Art Blocks launches by line: the early factory, playground and curated lines (outline)
# against Studio (bright), by year from 2021.
im, d = new()
x0, x1, yb, yt = 60, 690, 440, 50
d.line([(x0, yb), (x1, yb)], fill=AX, width=2)
for g in (.25, .5, .75, 1): dashed(d, yb - g * (yb - yt), x0, x1)
YY = [y for y in Y if y['y'] >= 2021]; bw2 = (x1 - x0) / len(YY)
for i, y in enumerate(YY):
    bx = x0 + i * bw2
    d.rectangle([bx + 16, yb - (yb - yt), bx + bw2 - 16, yb], outline=DIM + 40, width=3)
    d.rectangle([bx + 16, yb - y['studio'] * (yb - yt), bx + bw2 - 16, yb], fill=HI)
im.save(f'{OUT}/studio.png')
print('ok')
