# Figures for article 6.08: python3 scripts/art81.py issues/6/articles/08/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo81_out.json.
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo81_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: a column of input points on the left, a grid of small modules (squares of dots) in the middle, and a
# merged block on the right; each input is routed by a thin line to one or two modules, and modules feed the
# block. Bright modules are active, dim ones idle.
random.seed(608)
im, d = new(4)
mods = [(300 + 70 * (i % 4), 60 + 72 * (i // 4)) for i in range(20)]
active = set(random.sample(range(20), 7))
ins = [(60, 40 + 400 * k / 23) for k in range(24)]
for x, y in ins:
    for j in random.sample(sorted(active), 1 + (random.random() < 0.3)):
        mx, my = mods[j]; d.line([(x, y), (mx - 22, my)], fill=55, width=1)
for j in active:
    mx, my = mods[j]; d.line([(mx + 22, my), (640, 240)], fill=70, width=1)
for j, (mx, my) in enumerate(mods):
    v = 235 if j in active else 70
    for a in range(5):
        for b in range(5): d.rectangle([mx - 18 + 8 * a, my - 18 + 8 * b, mx - 14 + 8 * a, my - 14 + 8 * b], fill=v)
for x, y in ins: d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=200)
for a in range(9):
    for b in range(9): d.rectangle([610 + 8 * a, 204 + 8 * b, 614 + 8 * a, 208 + 8 * b], fill=245)
im.save(f'{OUT}/cover.png')

# Routing: for each of the five settings (columns), the share of test inputs per expert as stacked horizontal
# bands (eight experts, sorted by load); bright tall bands mean a few overloaded experts. Under each column a bar
# for normalized test error (lower is better).
M = D['moe']; modes = ['none', 'switch', 'bias']
im, d = new()
for c, mode in enumerate(modes):
    x0 = 70 + c * 220; tr = M[mode][0]['trace']
    # load over training: max load per step (line) and experts in use (dots)
    pts = [(x0 + 170 * i / (len(tr) - 1), 280 - 230 * t[1]) for i, t in enumerate(tr)]
    d.line([(x0, 280), (x0 + 170, 280)], fill=110); d.line([(x0, 50), (x0, 280)], fill=60)
    d.line([(x0, 280 - 230 / 8), (x0 + 170, 280 - 230 / 8)], fill=50)       # perfect balance, 1/8
    d.line(pts, fill=235, width=2)
    for i, t in enumerate(tr[::3]):
        d.ellipse([x0 + 170 * 3 * i / (len(tr) - 1) - 2, 290 + 8 * (8 - t[2]) - 2, x0 + 170 * 3 * i / (len(tr) - 1) + 2, 290 + 8 * (8 - t[2]) + 2], fill=150)
    e = sum(r['nmse'] for r in M[mode]) / 3; n = sum(r['nmi'] for r in M[mode]) / 3
    d.rectangle([x0, 380, x0 + 170 * e / 0.05, 400], fill=200)
    d.rectangle([x0, 420, x0 + 170 * n, 440], fill=120)
for c, mode in enumerate(['dense_active', 'dense_total']):
    e = sum(r['nmse'] for r in M[mode]) / 3
    d.rectangle([70 + c * 220, 455, 70 + c * 220 + 170 * e / 0.05, 470], fill=80)
im.save(f'{OUT}/routing.png')

# Merging: share of the fine-tuning gain kept by each merge (columns: averaging, task arithmetic, TIES, DARE) as
# the number of merged tasks grows (2, 4, 8: three bars per column, brighter = fewer tasks). Right: the task
# arithmetic curve over the scaling coefficient for four tasks (one line per seed).
B = D['merge']['by_n']
def kept(r, k): return (r[k] - r['pretrained']) / (1 - r['pretrained'])
im, d = new()
d.line([(40, 400), (430, 400)], fill=110)
for c, k in enumerate(['average', 'task_arithmetic', 'ties', 'dare']):
    for j, (n, v) in enumerate([('2', 245), ('4', 170), ('8', 100)]):
        val = sum(kept(r, k) for r in B[n]) / len(B[n])
        x = 50 + c * 95 + j * 26
        d.rectangle([x, 400 - 330 * max(val, 0), x + 20, 400], fill=v)
lam = D['merge']['lambda']
d.line([(480, 400), (690, 400)], fill=110); d.line([(480, 70), (480, 400)], fill=60)
for s, rows in lam.items():
    lo = min(r[1] for rr in lam.values() for r in rr); hi = 1.0
    pts = [(480 + 210 * l / 1.2, 400 - 330 * (v - lo) / (hi - lo)) for l, v in rows]
    d.line(pts, fill=220, width=2)
im.save(f'{OUT}/merging.png')
print('ok')
