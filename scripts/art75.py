# Figures for article 6.03: python3 scripts/art75.py issues/6/articles/03/images
# Grayscale, no text. Data from scripts/demo75_out.json (scripts/demo75.py) and from numbers reported in the cited
# papers (listed below); the cover is an original composition.
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo75_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
x0, x1, y0, y1 = 60, W - 40, H - 50, 40
def frame(d): d.line([x0, y0, x1, y0], fill=AX); d.line([x0, y0, x0, y1], fill=AX)

# Cover: a lattice of state cells, most dark, a few lit (reachable), one bright path threading through
# and stopping at the frame of a smaller boxed region: a proof that covers part of the space.
random.seed(603)
im, d = new(4)
n, m, s, ox, oy = 26, 17, 24, 48, 36
for i in range(n):
    for j in range(m):
        x, y = ox + i * s, oy + j * s
        c = 34 if random.random() > 0.12 else 110
        d.rectangle([x + 3, y + 3, x + s - 3, y + s - 3], outline=c)
path = [(2, 14)]
while len(path) < 40:
    i, j = path[-1]
    i, j = (i + 1, j) if random.random() < 0.6 else (i, max(1, j - 1) if random.random() < 0.6 else min(m - 2, j + 1))
    path.append((min(i, n - 3), j))
pts = [(ox + i * s + s // 2, oy + j * s + s // 2) for i, j in path]
d.line(pts, fill=235, width=3)
for p in pts[::3]: d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=245)
d.rectangle([ox + 4 * s - 4, oy + 3 * s - 4, ox + 17 * s + 4, oy + 13 * s + 4], outline=200, width=2)
im = im.filter(ImageFilter.GaussianBlur(0.3)); im.save(f'{OUT}/cover.png')

# Explosion: reachable states of the N-process filter lock, log scale bars.
im, d = new(); frame(d)
X = D['explosion']
ly = lambda v: y0 - (math.log10(v) - 0) / (6 - 0) * (y0 - y1)
for k in range(0, 7): d.line([x0, ly(10 ** k), x1, ly(10 ** k)], fill=35)
for i, r in enumerate(X):
    cx = x0 + (i + 0.5) * (x1 - x0) / len(X)
    d.rectangle([cx - 50, ly(r['states']), cx + 50, y0], fill=MID - i * 10, outline=HI)
im.save(f'{OUT}/explosion.png')

# Braking: speed (x) against gap (y). Curve g = v^2/2B; band where the guard permits accelerating for T = 0.1;
# arrow for z3's counterexample with a 0.2 s real period.
A, B, T = 2.0, 5.0, 0.1
im, d = new(); frame(d)
cex = D['braking'][1]['cex']
vmax, gmax = 0.4, 0.08
lx = lambda v: x0 + v / vmax * (x1 - x0); lyg = lambda g: y0 - g / gmax * (y0 - y1)
for k in range(200):
    v = k / 199 * vmax
    gb = v * v / (2 * B); gg = gb + (A / B + 1) * (A * T * T / 2 + v * T)
    d.line([lx(v), lyg(min(gg, gmax)), lx(v), lyg(gmax)], fill=40)
pts = [(lx(k / 199 * vmax), lyg(min((k / 199 * vmax) ** 2 / (2 * B), gmax))) for k in range(200)]
d.line(pts, fill=HI, width=3)
pts2 = [(lx(v), lyg(min(v * v / (2 * B) + (A / B + 1) * (A * T * T / 2 + v * T), gmax))) for v in [k / 199 * vmax for k in range(200)]]
d.line(pts2, fill=MID, width=1)
p0 = (lx(cex['v']), lyg(cex['g'])); p1 = (lx(cex['v_after']), lyg(cex['g_after']))
d.line([p0, p1], fill=255, width=3); d.ellipse([p0[0] - 6, p0[1] - 6, p0[0] + 6, p0[1] + 6], outline=255, width=2)
ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
for sgn in (-1, 1):
    d.line([p1, (p1[0] - 14 * math.cos(ang + sgn * 0.45), p1[1] - 14 * math.sin(ang + sgn * 0.45))], fill=255, width=3)
im.save(f'{OUT}/braking.png')

# Gap: accepted (light) against semantically right (dark), as reported:
# Verified but Vacuous (arXiv 2611.05590) 99.1 / 1.9; VerusEval (2610.26464) 100 / 42.3;
# TLA+-Bench (2607.23425) 69 / 41; NASA TLA+ pilot (2612.04376) 88 / 75.
im, d = new(); frame(d)
G = [(99.1, 1.9), (100, 42.3), (69, 41), (88, 75)]
ly = lambda p: y0 - p / 100 * (y0 - y1)
for k in (25, 50, 75, 100): d.line([x0, ly(k), x1, ly(k)], fill=35)
for i, (acc, ok) in enumerate(G):
    cx = x0 + (i + 0.5) * (x1 - x0) / len(G)
    d.rectangle([cx - 52, ly(acc), cx - 4, y0], fill=210)
    d.rectangle([cx + 4, ly(ok), cx + 52, y0], fill=90, outline=HI)
im.save(f'{OUT}/gap.png')

# Matrix: 12 domains x 6 method families; brightness = fit (0..3) as judged in the article's decision matrix.
im, d = new();
M = [  # static, bounded, model/IC3, auto-active, interactive, monitor/sim
 [0, 1, 3, 1, 2, 2],  # protocol design
 [3, 3, 0, 2, 1, 1],  # service code
 [2, 3, 0, 3, 3, 1],  # systems code
 [2, 1, 1, 3, 3, 0],  # crypto
 [1, 3, 3, 0, 1, 1],  # hardware block
 [0, 3, 2, 0, 3, 1],  # processor
 [0, 1, 2, 0, 3, 3],  # hybrid control
 [1, 2, 3, 0, 0, 2],  # PLC
 [0, 2, 1, 0, 0, 3],  # neural
 [2, 1, 0, 1, 3, 1],  # numerics
 [0, 0, 3, 0, 1, 3],  # probabilistic
 [0, 0, 0, 0, 1, 3]]  # mechanical
cw, ch = 86, 30; gx, gy = (W - 6 * cw) // 2, (H - 12 * ch) // 2
for r, row in enumerate(M):
    for c, v in enumerate(row):
        x, y = gx + c * cw, gy + r * ch
        d.rectangle([x + 2, y + 2, x + cw - 2, y + ch - 2], fill=[18, 70, 150, 240][v], outline=40)
im.save(f'{OUT}/matrix.png')
print('figures written to', OUT)
