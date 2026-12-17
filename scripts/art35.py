# Figures for article 2.11: python3 scripts/art35.py issues/2/articles/11/images
# Greyscale, no text. Data from scripts/demo35_out.json.
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo35_out.json'))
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
def dot(d, p, r, c): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)

# Cover: a thread spun from short overlapping fibers; no fiber runs the whole length (PI 67).
im, d = new()
import random; random.seed(4)
for k in range(46):
    x0 = 20 + k * 14 + random.randint(-10, 10); L = random.randint(90, 210); ph = random.random() * 6.3; amp = random.randint(18, 70)
    pts = []
    for t in range(0, L, 3):
        x = x0 + t; pts.append((x, 240 + amp * math.sin((x / 55.0) + ph) * math.cos((x - x0) / L * math.pi / 2)))
    d.line(pts, fill=[DIM, MID, HI][k % 3], width=5)
im.save(f'{OUT}/cover.png')

# Titles mentioning each philosopher per year, 2000-2025 (OpenAlex). Bright: Wittgenstein.
im, d = new(); frame(d)
T = D['counts']['title']; yrs = list(range(2000, 2026)); top = 1100
fx = lambda y: 75 + (y - 2000) / 25 * 600; fy = lambda v: 430 - v / top * 380
hgrid(d, [fy(v) for v in (250, 500, 750, 1000)])
for name, c, w in (('heidegger', MID, 3), ('derrida', DIM + 20, 3), ('husserl', DIM, 3), ('frege', DIM, 2), ('wittgenstein', HI, 6)):
    pts = [(fx(y), fy(T[name].get(str(y), 0))) for y in yrs]
    d.line(pts, fill=c, width=w)
    if name == 'wittgenstein':
        for p in pts: dot(d, p, 5, HI)
im.save(f'{OUT}/counts.png')

# Works mentioning Wittgenstein plus a topic, per year (title or abstract, OpenAlex), 2000-2025.
im, d = new(); frame(d)
A = D['counts']['ai']; top = 60; fy = lambda v: 430 - v / top * 380
hgrid(d, [fy(v) for v in (15, 30, 45, 60)])
for lab, c, w in (('rule-following', MID, 4), ('ordinary language', DIM + 30, 4), ('hinge', HI, 4), ('artificial intelligence', HI, 7)):
    pts = [(fx(y), fy(A[lab].get(str(y), 0))) for y in yrs]
    if lab == 'artificial intelligence':
        for p in pts: dot(d, p, 6, HI)
        d.line(pts, fill=HI, width=3)
    elif lab == 'hinge':
        for i in range(len(pts) - 1): dashed(d, pts[i], pts[i + 1], HI, 10, 3)
    else: d.line(pts, fill=c, width=w)
im.save(f'{OUT}/topics.png')

# Plus, quus and five learners at the input (100, 100): bars. Dashed bright: plus (200); dashed dim: quus (5).
im, d = new(); frame(d)
Q = D['quus']; L = list(Q['learners'].values()); top = 220; fy = lambda v: 430 - v / top * 380
hgrid(d, [fy(v) for v in (50, 100, 150, 200)])
for i, l in enumerate(L):
    x = 110 + i * 115; v = l['preds'][1]
    d.rectangle([x, fy(v), x + 60, 430], fill=HI if abs(v - 200) < 15 else MID)
dashed(d, (60, fy(200)), (690, fy(200)), HI, 14, 3); dashed(d, (60, fy(5)), (690, fy(5)), DIM + 40, 14, 3)
im.save(f'{OUT}/quus.png')

# Family resemblance: games (rows) by features (columns). Filled = has the feature. No column is full.
im, d = new()
F = D['family']; J = F['jaccard']
import numpy as np
order = list(range(len(F['games'])))
# rebuild matrix from feature_share is not enough; recompute from demo source table via jaccard is lossy, so re-import
spec = __import__('importlib.util').util.spec_from_file_location('x', f'{HERE}/demo35.py')
src = open(f'{HERE}/demo35.py').read(); s = src.index('G = {'); e = src.index('}', s)
G = eval(src[s + 4:e + 1]); M = np.array(list(G.values()))
cw, ch = 46, 30; x0 = (W - cw * M.shape[1]) // 2; y0 = (H - ch * M.shape[0]) // 2
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        box = [x0 + j * cw + 4, y0 + i * ch + 4, x0 + (j + 1) * cw - 4, y0 + (i + 1) * ch - 4]
        if M[i, j]: d.rectangle(box, fill=HI if j == 7 else MID)
        else: d.rectangle(box, outline=DIM, width=2)
im.save(f'{OUT}/family.png')
print('ok', sorted(os.listdir(OUT)))
