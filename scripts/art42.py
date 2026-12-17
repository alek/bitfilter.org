# Figures for article 3.06: python3 scripts/art42.py issues/3/articles/06/images
# Greyscale, no text. Data from scripts/demo42_out.json.
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo42_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def frame(d): d.line([(60, 430), (690, 430)], fill=AX, width=4); d.line([(60, 430), (60, 40)], fill=AX, width=4)
def hgrid(d, ys):
    for y in ys: d.line([(50, y), (60, y)], fill=AX, width=3); dashed(d, (65, y), (690, y), 40, 12, 1)

# Cover: nested boundaries. Outer rack, hosts, VMs, containers, a process at the center.
im, d = new()
cx, cy = 360, 240
for k, (w, h, c, wd) in enumerate([(660, 420, DIM, 3), (540, 340, MID, 3), (420, 262, DIM + 30, 5), (300, 186, MID, 3), (180, 110, HI, 5)]):
    box = [cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2]
    if k % 2:
        for side in ((box[0], box[1], box[2], box[1]), (box[2], box[1], box[2], box[3]), (box[2], box[3], box[0], box[3]), (box[0], box[3], box[0], box[1])):
            dashed(d, side[:2], side[2:], c, 16, wd)
    else: d.rectangle(box, outline=c, width=wd)
d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=HI)
im.save(f'{OUT}/cover.png')

# Start costs on this machine, log scale 10 us .. 10 s. One bar per mechanism.
im, d = new(); frame(d)
S = D['start']; vals = list(S.values())
fy = lambda s: 430 - (math.log10(s) + 5) / 6 * 380
hgrid(d, [fy(v) for v in (1e-4, 1e-3, 1e-2, 1e-1, 1, 10)])
for i, v in enumerate(vals):
    x = 90 + i * (600 / len(vals)); d.rectangle([x, fy(v), x + 60, 430], fill=HI if i == len(vals) - 1 else MID)
im.save(f'{OUT}/start.png')

# Cold start of one inference replica: stacked bars (pull, init, weights, warm-up), 0..130 s.
im, d = new(); frame(d)
R = list(D['coldstart']['rows'].values()); top = 130; fy = lambda s: 430 - s / top * 380
hgrid(d, [fy(v) for v in (30, 60, 90, 120)])
shades = {'pull': DIM, 'init': MID, 'weights': HI, 'warm': AX}
for i, r in enumerate(R):
    x = 95 + i * 100; y = 430
    for k in ('pull', 'init', 'weights', 'warm'):
        h = r[k] / top * 380
        if h > 0: d.rectangle([x, y - h, x + 60, y], fill=shades[k]); d.line([(x, y - h), (x + 60, y - h)], fill=BG, width=2)
        y -= h
im.save(f'{OUT}/coldstart.png')

# Gang scheduling: mean job completion time (bars) for first-fit gang (B) and topology-aware gang (C),
# with a 10% cross-rack slowdown (left pair) and without (right pair). Scale 0..70.
im, d = new(); frame(d)
G = D['gang']; top = 70; fy = lambda s: 430 - s / top * 380
hgrid(d, [fy(v) for v in (20, 40, 60)])
pairs = [(G['policies']['B']['mean_jct'], G['policies']['C']['mean_jct']), (G['no_slowdown']['B']['mean_jct'], G['no_slowdown']['C']['mean_jct'])]
for k, (b, c) in enumerate(pairs):
    x = 130 + k * 300
    d.rectangle([x, fy(b), x + 80, 430], fill=MID); d.rectangle([x + 100, fy(c), x + 180, 430], fill=HI)
im.save(f'{OUT}/gang.png')

# Deadlock without gang semantics: share of GPU time busy vs held idle by partly allocated jobs, per policy.
im, d = new(); frame(d)
P = G['policies']; fy = lambda s: 430 - s * 380
hgrid(d, [fy(v) for v in (0.25, 0.5, 0.75, 1.0)])
for i, k in enumerate(('A', 'B', 'C')):
    x = 140 + i * 180; busy, idle = P[k]['busy'], P[k]['idle_held']
    d.rectangle([x, fy(busy), x + 90, 430], fill=HI)
    if idle > 0: d.rectangle([x, fy(busy + idle), x + 90, fy(busy)], fill=DIM)
im.save(f'{OUT}/deadlock.png')
print('ok', sorted(os.listdir(OUT)))
