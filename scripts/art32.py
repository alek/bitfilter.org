# Figures for article 2.08 (generative retrieval): python3 scripts/art32.py issues/2/articles/08/images
# Greyscale, no text. octen.png uses the figures in the Octen-WebGR abstract (2610.35256); the rest are schematics.
import os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
new = lambda w=W, h=H: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (w, h), BG))
def dashed(d, p0, p1, c=AX, step=14, w=4):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def dot(d, p, r, c): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def ring(d, p, r, c, w=4): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], outline=c, width=w)

# A prefix tree laid out left to right: depth levels, fan-out k. Returns node positions per level.
def tree(d, x0, x1, y0, y1, fan, path, pruned=(), bright_w=6, thin=3, rad=1):
    levels = [[(0, (y0 + y1) / 2)]]
    for lv in range(1, len(fan) + 1):
        n = 1
        for f in fan[:lv]: n *= f
        xs = x0 + (x1 - x0) * lv / len(fan)
        levels.append([(i, y0 + (y1 - y0) * (i + .5) / n) for i in range(n)])
    for lv in range(1, len(levels)):
        f = fan[lv - 1]
        xa = x0 + (x1 - x0) * (lv - 1) / len(fan); xb = x0 + (x1 - x0) * lv / len(fan)
        for i, y in levels[lv]:
            pi = i // f; py = levels[lv - 1][pi][1]
            idx = 0  # index of the bright path's node at this level
            for k in range(lv): idx = idx * fan[k] + path[k]
            bright = (i == idx)
            if (lv, i) in pruned: dashed(d, (xa, py), (xb, y), DIM, 10, 3)
            else: d.line([(xa, py), (xb, y)], fill=HI if bright else 140, width=bright_w if bright else thin)
    for lv, row in enumerate(levels):
        x = x0 + (x1 - x0) * lv / len(fan)
        idx = 0
        for k in range(lv): idx = idx * fan[k] + path[k]
        for i, y in row:
            r = (9 if lv < len(fan) else 6) * rad
            if (lv, i) in pruned: ring(d, (x, y), r, DIM, 2)
            else: dot(d, (x, y), r, HI if i == idx else MID)

# Cover: a prefix tree with one bright path to a leaf.
im, d = new()
tree(d, 70, 650, 40, 440, [3, 3, 3], [1, 0, 2], bright_w=12, thin=6, rad=1.4)
im.save(f'{OUT}/cover.png')

# Two pipelines: dense (top) encodes a query and searches a cloud of stored vectors; generative (bottom) is one model emitting a path.
im, d = new()
random.seed(4)
dot(d, (60, 120), 14, HI); d.line([(80, 120), (170, 120)], fill=MID, width=4)
d.rectangle([170, 90, 240, 150], outline=MID, width=4)
d.line([(240, 120), (330, 120)], fill=MID, width=4)
d.rectangle([330, 30, 690, 210], outline=DIM, width=3)
pts = [(random.uniform(350, 670), random.uniform(45, 195)) for _ in range(120)]
q = (560, 110)
for p in pts:
    near = math.hypot(p[0] - q[0], p[1] - q[1]) < 38
    dot(d, p, 4, HI if near else 90)
ring(d, q, 40, HI, 3)
d.line([(40, 240), (680, 240)], fill=DIM, width=2)
dot(d, (60, 360), 14, HI); d.line([(80, 360), (170, 360)], fill=MID, width=4)
d.rectangle([170, 290, 330, 430], outline=MID, width=5, fill=25)
for i in range(4):
    x = 390 + i * 80
    d.rectangle([x, 340, x + 50, 380], fill=HI if i < 3 else MID)
    if i: d.line([(x - 30, 360), (x, 360)], fill=MID, width=3)
d.line([(330, 360), (390, 360)], fill=MID, width=4)
im.save(f'{OUT}/pipelines.png')

# Hierarchical k-means: points in three clusters, each split in three; one point's nested cells bright.
im, d = new()
random.seed(7)
centers = [(175, 160), (525, 150), (360, 345)]
for ci, (cx, cy) in enumerate(centers):
    ring(d, (cx, cy), 110, HI if ci == 2 else MID, 4)
    for sj in range(3):
        a = sj * 2 * math.pi / 3 + .5
        sx, sy = cx + 52 * math.cos(a), cy + 52 * math.sin(a)
        ring(d, (sx, sy), 42, HI if (ci == 2 and sj == 1) else 80, 3)
        for _ in range(9):
            r, t = random.uniform(0, 28), random.uniform(0, 2 * math.pi)
            dot(d, (sx + r * math.cos(t), sy + r * math.sin(t)), 4, 120)
a = 2 * math.pi / 3 + .5
dot(d, (360 + 52 * math.cos(a) + 8, 345 + 52 * math.sin(a) - 6), 9, HI)
im.save(f'{OUT}/kmeans.png')

# Residual quantization: arrows head to tail, each shorter, closing in on a target (ring).
im, d = new()
o = (90, 400); target = (600, 110)
d.line([(60, 430), (680, 430)], fill=DIM, width=2); d.line([(60, 430), (60, 40)], fill=DIM, width=2)
dashed(d, o, target, DIM, 14, 3)
steps = [(360, -170), (190, -40), (-60, -70), (20, -10)]
p = o
for i, (dx, dy) in enumerate(steps):
    q = (p[0] + dx, p[1] + dy)
    d.line([p, q], fill=[HI, 200, 160, 130][i], width=[8, 6, 5, 4][i])
    dot(d, q, [10, 8, 7, 6][i], [HI, 200, 160, 130][i])
    p = q
dot(d, o, 10, MID); ring(d, target, 18, HI, 4)
im.save(f'{OUT}/rq.png')

# Constrained beam search over a prefix tree: invalid continuations dashed, two beams bright.
im, d = new()
tree(d, 70, 650, 30, 450, [3, 3, 2], [2, 1, 0], pruned={(1, 0), (2, 0), (2, 1), (2, 2), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5)})
im.save(f'{OUT}/trie.png')

# Octen-WebGR, from its abstract. Left group: top-1 on all navigational traffic (Octen-WebGR 59.6, click-enhanced dense 46.5,
# best frontier LLM from memory 37.5). Right group: unseen queries for pages with history (30.9, dense+click prior 21.4, dense 17.2).
im, d = new()
d.line([(50, 430), (690, 430)], fill=AX, width=4); d.line([(50, 430), (50, 40)], fill=AX, width=4)
for k in (10, 20, 30, 40, 50, 60):
    y = 430 - k / 65 * 380; d.line([(40, y), (50, y)], fill=AX, width=3); dashed(d, (55, y), (690, y), 35, 12, 1)
for g, vals in enumerate([(59.6, 46.5, 37.5), (30.9, 21.4, 17.2)]):
    for i, v in enumerate(vals):
        x = 90 + g * 320 + i * 90; y = 430 - v / 65 * 380
        d.rectangle([x, y, x + 70, 430], fill=[HI, MID, 95][i])
im.save(f'{OUT}/octen.png')

# Complementary sides: a grid of queries (rows, seen to unseen) by pages (columns, popular to rare); generative wins the bright region, dense the mid one.
im, d = new()
n, m = 6, 9
for r in range(n):
    for c in range(m):
        x, y = 100 + c * 62, 50 + r * 64
        gen = c < 5
        d.rectangle([x, y, x + 52, y + 52], fill=HI if (gen and r >= 2) else (MID if not gen else 60))
im.save(f'{OUT}/sides.png')
print('figures written')
