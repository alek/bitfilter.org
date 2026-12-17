# Figures for article 16 (philosophy of language since 2024): python3 scripts/art16.py issues/16/images
# Charts read scripts/phil_data.json (phil16_data.py) and scripts/lm_data.json (lm16.py). No text in the images.
import json, os, sys, math, random
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'phil_data.json')))
L = json.load(open(os.path.join(HERE, 'lm_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
def dashed(d, y, x0, x1, c=DIM):
    for xx in range(int(x0), int(x1), 10): d.line([(xx, y), (xx + 3, y)], fill=c)
YEARS = P['years']

# Cover: a row of word-blocks on the left, each sending a thin line out toward a cluster of points on the
# right (the world), and a second row whose lines run only back into the other words.
random.seed(16)
im, d = new()
words = [(60 + random.randint(0, 20), 70 + i * 48, random.randint(40, 120)) for i in range(8)]
targets = [(520 + random.gauss(0, 50), 240 + random.gauss(0, 90)) for _ in range(40)]
for x, y, w in words:
    d.rectangle([x, y, x + w, y + 22], fill=HI)
for i, (x, y, w) in enumerate(words):
    if i % 2 == 0:
        tx, ty = random.choice(targets)
        d.line([(x + w + 6, y + 11), (tx, ty)], fill=MID, width=2)
    else:
        j = (i + 3) % len(words); x2, y2, w2 = words[j]
        cx = x + w + 120
        d.line([(x + w + 6, y + 11), (cx, (y + y2) / 2 + 11), (x2 + w2 + 6, y2 + 11)], fill=DIM + 30, width=2)
for tx, ty in targets:
    r = random.choice([3, 4, 6]); d.ellipse([tx - r, ty - r, tx + r, ty + r], fill=HI if r == 6 else MID)
im.save(f'{OUT}/cover.png')

# Octopus: two islands joined by a cable, with a listener tapping the cable in the middle (Bender and Koller).
im, d = new()
for cx in (110, 610):
    d.ellipse([cx - 90, 330, cx + 90, 400], fill=MID)
    d.rectangle([cx - 8, 300, cx + 8, 340], fill=HI)
pts = [(110, 380 + 0)]
for x in range(110, 611, 5): pts.append((x, 400 + 40 * math.sin((x - 110) / 500 * math.pi)))
d.line(pts, fill=HI, width=4)
ox, oy = 360, 440
d.ellipse([ox - 26, oy - 40, ox + 26, oy + 6], fill=HI)
for k in range(6):
    a = math.pi * (0.15 + 0.7 * k / 5)
    d.line([(ox, oy), (ox + 60 * math.cos(a), oy + 30 * math.sin(a) - 4)], fill=HI, width=4)
for i in range(18):  # signals along the cable
    x = 130 + i * 27; y = 400 + 40 * math.sin((x - 110) / 500 * math.pi)
    d.rectangle([x - 3, y - 14, x + 3, y - 8], fill=AX)
d.line([(0, 250), (W, 250)], fill=DIM, width=2)
for i in range(30):
    x = 20 + i * 24; d.arc([x, 230, x + 24, 270], 200, 340, fill=DIM, width=2)
im.save(f'{OUT}/octopus.png')

# Journals: share of abstracts mentioning language models, general journals (bright) and language journals
# (outline), 2016 to 2026; dashed lines every 1%.
im, d = new()
x0, x1, yb, yt = 60, 690, 440, 50
d.line([(x0, yb), (x1, yb)], fill=AX, width=2)
share = lambda s, k, y: P['sets'][s][k][str(y)] / max(1, P['sets'][s]['abstract'][str(y)])
top = 0.035
for g in (0.01, 0.02, 0.03): dashed(d, yb - g / top * (yb - yt), x0, x1)
bw = (x1 - x0) / len(YEARS)
for i, y in enumerate(YEARS):
    bx = x0 + i * bw
    v = share('gen', 'llm', y); d.rectangle([bx + 8, yb - v / top * (yb - yt), bx + bw / 2, yb], fill=HI)
    v = share('lang', 'llm', y); d.rectangle([bx + bw / 2 + 2, yb - v / top * (yb - yt), bx + bw - 8, yb], outline=MID, width=3)
im.save(f'{OUT}/journals.png')

# Topics: eight small panels, one per topic, each the share of abstracts (all 22 journals) per year 2016-2026,
# scaled to its own maximum. Order: language models, AI, slurs, injustice, conceptual engineering, assertion,
# conditionals, reference.
im, d = new()
TOP = ['llm', 'ai', 'propaganda', 'slur', 'engineering', 'injustice', 'assertion', 'reference']
both = lambda k, y: (P['sets']['gen'][k][str(y)] + P['sets']['lang'][k][str(y)]) / max(1, P['sets']['gen']['abstract'][str(y)] + P['sets']['lang']['abstract'][str(y)])
for n, k in enumerate(TOP):
    px, py = 30 + (n % 4) * 172, 40 + (n // 4) * 220
    vals = [both(k, y) for y in YEARS]; m = max(vals) or 1
    d.line([(px, py + 180), (px + 150, py + 180)], fill=AX, width=2)
    for i, v in enumerate(vals):
        bx = px + i * (150 / len(YEARS))
        d.rectangle([bx + 2, py + 180 - v / m * 170, bx + 150 / len(YEARS) - 2, py + 180], fill=HI if i >= 8 else MID)
im.save(f'{OUT}/topics.png')

# Tests by model size: one row per test, one column per Pythia size (70M to 2.8B); square size is accuracy
# above chance, bright at 75% or more, mid-grey 50-75%, dim below 50%.
ORDER = ['agree', 'ever', 'every', 'too', 'again', 'the', 'scale', 'might', 'moore']
cols = list(L['models'])
im, d = new()
cw, rh = 600 / len(cols), 440 / len(ORDER)
for j, m in enumerate(cols):
    for i, t in enumerate(ORDER):
        a = L['models'][m][t]['acc']; cx, cy = 90 + j * cw + cw / 2, 30 + i * rh + rh / 2
        r = max(1.5, (rh / 2 - 4) * max(0, a - .5) / .5)
        d.rectangle([cx - r, cy - r, cx + r, cy + r], fill=HI if a >= .75 else (MID if a >= .5 else DIM))
for i in range(len(ORDER)): d.line([(40, 30 + i * rh + rh / 2), (70, 30 + i * rh + rh / 2)], fill=DIM, width=2)
im.save(f'{OUT}/sizes.png')

# Vectors: a cloud of word points in which a few pairs are joined by parallel arrows (the analogy geometry
# of distributional semantics).
random.seed(3)
im, d = new()
for _ in range(500):
    x, y = random.gauss(360, 170), random.gauss(240, 110)
    if 10 < x < 710 and 10 < y < 470: d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=DIM + 20)
dx, dy = 150, -90
for x, y in [(140, 300), (220, 380), (330, 330), (420, 410), (180, 200)]:
    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=HI); d.ellipse([x + dx - 7, y + dy - 7, x + dx + 7, y + dy + 7], fill=HI)
    d.line([(x, y), (x + dx - 9, y + dy + 5)], fill=MID, width=3)
im.save(f'{OUT}/vectors.png')
print('ok')
