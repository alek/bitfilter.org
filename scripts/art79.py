# Figures for article 6.06: python3 scripts/art79.py issues/6/articles/06/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo79_out.json.
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo79_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: a noisy cloud on the left; on the right the same points folded into a few tight clusters along a curve,
# with faint lines joining a sample of matching points across the gap (an encoder discarding unpredictable detail).
random.seed(606)
im, d = new(3)
centers = [(470 + 190 * t, 240 + 120 * math.sin(3.2 * t - 1.2)) for t in [i / 5 for i in range(6)]]
pts = []
for k in range(1400):
    c = random.randrange(len(centers))
    lx, ly = random.gauss(170, 85), random.gauss(240, 120)
    rx, ry = centers[c][0] + random.gauss(0, 7), centers[c][1] + random.gauss(0, 7)
    pts.append((lx, ly, rx, ry))
inside = [q for q in pts if 30 < q[0] < 330 and 30 < q[1] < H - 30]
for lx, ly, rx, ry in inside[:70]:
    d.line([(lx, ly), (rx, ry)], fill=45, width=1)
for lx, ly, rx, ry in inside:
    v = random.choice([140, 180, 220]); d.ellipse([lx - 1, ly - 1, lx + 1, ly + 1], fill=v)
for lx, ly, rx, ry in pts:
    d.ellipse([rx - 1, ry - 1, rx + 1, ry + 1], fill=240)
d.line([(370, 40), (370, H - 40)], fill=90, width=1)
im.save(f'{OUT}/cover.png')

# Toy results: for each rho (columns), three pairs of bars (MAE, JEPA-EMA, JEPA-SIGReg); bright = R2 semantic,
# dim = R2 nuisance. Bottom strip: mean embedding spread during training for EMA (mid), SIGReg (bright dashed
# effect via dots) and the naive JEPA (dim, falling to zero), log scale.
SW = D['sweep']; R = ['0.0', '0.1', '0.3', '0.6', '1.0']; M = ['mae', 'jepa_ema', 'jepa_sigreg']
def mean(rho, m, k): r = SW[f'{rho}|{m}']; return sum(max(0.0, x[k]) for x in r) / len(r)
im, d = new()
x0, x1, ytop, ybase = 50, W - 30, 30, 300
d.line([(x0, ybase), (x1, ybase)], fill=110)
colw = (x1 - x0) / len(R)
for i, rho in enumerate(R):
    cx = x0 + i * colw + 14
    for j, m in enumerate(M):
        bx = cx + j * (colw - 28) / 3
        bw = (colw - 28) / 3 / 2 - 4
        for k, (key, fill) in enumerate([('r2_semantic', 240), ('r2_nuisance', 95)]):
            v = mean(rho, m, key); xa = bx + k * (bw + 2)
            d.rectangle([xa, ybase - (ybase - ytop) * v, xa + bw, ybase], fill=fill)
    if i: d.line([(x0 + i * colw, ytop), (x0 + i * colw, ybase)], fill=40)
# training traces
yb0, yb1 = 330, 460
d.line([(x0, yb1), (x1, yb1)], fill=110)
def trace(rows, fill, dots=False):
    T = rows[0]['std_trace']; steps = T[-1][0]
    pts = []
    for idx in range(len(T)):
        s = sum(r['std_trace'][idx][1] for r in rows) / len(rows)
        y = yb1 - (yb1 - yb0) * (math.log10(max(s, 1e-3)) + 3) / 4     # 1e-3 .. 10
        pts.append((x0 + (x1 - x0) * T[idx][0] / steps, y))
    if dots:
        for p in pts: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=fill)
    d.line(pts, fill=fill, width=2)
trace(SW['0.1|jepa_ema'], 170); trace(SW['0.1|jepa_sigreg'], 250, dots=True); trace(SW['0.1|jepa_naive'], 90)
im.save(f'{OUT}/toy.png')
print('ok')
