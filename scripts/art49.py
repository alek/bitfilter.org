# Figures for article 4.01: python3 scripts/art49.py issues/4/articles/01/images
# Greyscale, no text. Data from scripts/demo49_out.json (measured).
import os, sys, json, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo49_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# Cover: an ownership tree. Boxes own boxes; faint lines are shared borrows from leaves back to owners;
# one bright path is the single mutable borrow.
random.seed(49)
im, d = new()
levels = [[(W // 2, 50)]]
for depth in range(1, 5):
    row = []; n = [1, 3, 7, 14, 24][depth]
    for k in range(n): row.append((int(40 + (W - 80) * (k + 0.5) / n), 50 + depth * 100))
    levels.append(row)
parent = {}
for depth in range(1, len(levels)):
    prev = levels[depth - 1]
    for p in levels[depth]:
        q = min(prev, key=lambda q: abs(q[0] - p[0]) + random.random() * 40); parent[p] = q
        d.line([q, p], fill=AX, width=2)
for p in levels[-1]:
    for _ in range(2):
        t = random.choice(levels[random.randint(1, 3)])
        d.line([p, t], fill=DIM, width=1)
p = levels[-1][9]
while p in parent: d.line([parent[p], p], fill=HI, width=6); p = parent[p]
for depth, row in enumerate(levels):
    s = 14 - depth * 2
    for x, y in row: d.rectangle([x - s, y - s, x + s, y + s], fill=MID if depth else HI, outline=HI)
im.save(f'{OUT}/cover.png')

# Contention: three runs per method, linear scale.
im, d = new(); C = D['contention']['runs']
tmax = max(max(r) for r in C) * 1.1; y1 = H - 40
for m in range(3):
    for k, r in enumerate(C):
        x = 90 + m * 200 + k * 50; h = (H - 80) * r[m] / tmax
        d.rectangle([x, y1 - max(h, 2), x + 38, y1], fill=[MID, AX, HI][m])
d.line([60, y1, W - 30, y1], fill=AX, width=2)
im.save(f'{OUT}/contention.png')

print('figures written to', OUT)
