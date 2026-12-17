# Figures for article 22 (research challenges in robotics): python3 scripts/art22.py issues/22/images
# Greyscale, no text. Data figures read scripts/rb_data.json (rb22.py); the data-scale chart uses published figures.
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'rb_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
x0, x1, yb, yt = 70, 680, 430, 40
def dashed(d, p0, p1, c=AX, step=14, w=4):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def axes(d): d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
def dot(d, p, r=8, c=HI): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)

# Cover: a planar arm of four links reaching toward a target, with fainter earlier poses.
im, d = new(); base = (170, 450)
def arm(angles, L=(150, 125, 95, 60)):
    pts = [base]; th = 0
    for a_, l in zip(angles, L):
        th += a_; p = pts[-1]; pts.append((p[0] + l * math.cos(th), p[1] - l * math.sin(th)))
    return pts
d.rectangle([base[0] - 50, base[1] - 6, base[0] + 50, base[1] + 30], fill=HI)
for k in range(5):
    t = k / 4
    ang = [1.55 - .45 * t, -.35 - .45 * t, -.55 - .1 * t, -.45 - .2 * t]
    pts = arm(ang); last = k == 4
    d.line(pts, fill=HI if last else 150 + 15 * k, width=12 if last else 5)
    for q in pts: dot(d, q, 12 if last else 6, HI if last else 150 + 15 * k)
tip = arm([1.1, -.8, -.65, -.65])[-1]
d.ellipse([tip[0] + 30, tip[1] - 22, tip[0] + 74, tip[1] + 22], outline=HI, width=7)
im.save(f'{OUT}/cover.png')

# A1: success vs number of demonstrations, BC (MID) vs DAgger (HI).
A = D['A']; ns = sorted({r['demos'] for r in A})
im, d = new(); axes(d)
X = lambda i: x0 + 30 + i / (len(ns) - 1) * (x1 - x0 - 60); Y = lambda v: yb - v * (yb - yt)
dashed(d, (x0, Y(1)), (x1, Y(1)), AX)
for m, c, w in [('BC', MID, 5), ('DAgger', HI, 7)]:
    pts = [(X(i), Y(next(r for r in A if r['demos'] == n and r['method'] == m)['success'])) for i, n in enumerate(ns)]
    d.line(pts, fill=c, width=w)
    for p in pts: (dot(d, p, 10, c) if m == 'DAgger' else d.rectangle([p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9], fill=c))
im.save(f'{OUT}/dagger.png')

# A2: fraction still on the road vs time, BC with 2, 5, 10 demos and DAgger with 2.
im, d = new(); axes(d)
ts = [0, 25, 50, 100, 200, 300, 400]
X = lambda t: x0 + t / 400 * (x1 - x0)
for (n, m), c, w in [((2, 'BC'), MID, 4), ((5, 'BC'), MID, 6), ((10, 'BC'), MID, 8), ((2, 'DAgger'), HI, 7)]:
    r = next(r for r in A if r['demos'] == n and r['method'] == m)
    pts = [(X(0), Y(1))] + [(X(t), Y(r['surv'][str(t)])) for t in ts[1:]]
    (d.line(pts, fill=c, width=w) if m == 'BC' else [dashed(d, pts[i], pts[i + 1], c, w=w) for i in range(len(pts) - 1)])
im.save(f'{OUT}/survival.png')

# B1: paths, 2x2 panels: demonstrations, MSE chunked, tokens chunked, flow per-step.
im, d = new()
panels = [('demo', None), ('mseH', None), ('tokH', None), ('flow1', None)]
pw, ph = 340, 220
for idx, (key, _) in enumerate(panels):
    ox, oy = 15 + (idx % 2) * (pw + 10), 15 + (idx // 2) * (ph + 10)
    d.rectangle([ox, oy, ox + pw, oy + ph], outline=DIM + 30, width=2)
    P = lambda x, y: (ox + 20 + (x + 2.7) / 5.4 * (pw - 40), oy + ph / 2 - y / 1.4 * (ph / 2 - 15))
    c = P(0, 0); r = 0.5 / 5.4 * (pw - 40)
    d.ellipse([c[0] - r, c[1] - r * (ph / 2 - 15) / 1.4 / ((pw - 40) / 5.4), c[0] + r, c[1] + r * (ph / 2 - 15) / 1.4 / ((pw - 40) / 5.4)], fill=MID)
    g = P(2.5, 0); dot(d, g, 7, HI)
    if key == 'demo': paths = [list(zip(xs, ys)) for xs, ys in zip(D['B_demo_x'], D['B_demo_y'])]
    else: paths = [[tuple(p) for p in tr] for tr in D['B_traj'][key]]
    for pth in paths[:10]:
        pts = [P(x, y) for x, y in pth if -2.7 <= x <= 2.7 and abs(y) <= 1.4]
        if len(pts) > 1: d.line(pts, fill=HI, width=3)
im.save(f'{OUT}/paths.png')

# B2: success by policy: six bars, pairs per family (per-step MID, chunked HI).
B = D['B']
im, d = new(); d.line([(x0, yb), (x1, yb)], fill=AX, width=4)
order = [(p, c) for p in ['mse', 'tok', 'flow'] for c in [False, True]]
bw = (x1 - x0) / 9
for i, (p, c) in enumerate(order):
    r = next(r for r in B if r['policy'] == p and r['chunk'] == c)
    xl = x0 + (i // 2) * 3 * bw + (i % 2) * bw + bw * .5
    h = max(r['success'], .004) * (yb - yt)
    d.rectangle([xl, yb - h, xl + bw * .9, yb], fill=HI if c else MID)
im.save(f'{OUT}/policies.png')

# Confidence interval width (Wilson, 95%) at p = 0.5 vs number of trials, log x.
im, d = new(); axes(d)
nsx = [5, 10, 20, 50, 100, 200, 500, 1000]
X = lambda n: x0 + math.log10(n / 5) / math.log10(200) * (x1 - x0); Y = lambda w: yb - w / 0.8 * (yb - yt)
def wilson(k, n, z=1.96):
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 2 * h
for p, c, w in [(0.5, HI, 7), (0.9, MID, 5)]:
    pts = [(X(n), Y(wilson(p * n, n))) for n in range(5, 1001, 5)]
    d.line(pts, fill=c, width=w)
dashed(d, (X(50), yb), (X(50), yt), AX)
im.save(f'{OUT}/ciwidth.png')

# Data scale: hours of robot or video data (log), bars: DROID 350, TRI LBM ~1,700, pi0-FAST 10,000, GEN-0 270,000 (claim), V-JEPA 2 video 1,000,000.
im, d = new(); d.line([(x0, yb), (x1, yb)], fill=AX, width=4)
vals = [350, 1700, 10000, 270000, 1000000]
bw = (x1 - x0) / len(vals)
for k in range(1, 7): dashed(d, (x0, yb - k / 6.3 * (yb - yt)), (x1, yb - k / 6.3 * (yb - yt)), AX, w=2)
for i, v in enumerate(vals):
    h = math.log10(v) / 6.3 * (yb - yt); box = [x0 + i * bw + 25, yb - h, x0 + (i + 1) * bw - 25, yb]
    if i < 3: d.rectangle(box, fill=HI)
    else: d.rectangle(box, fill=BG, outline=HI, width=7)
im.save(f'{OUT}/datascale.png')
print('ok')
