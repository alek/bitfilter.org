# Figures for article 6.01: python3 scripts/art73.py issues/6/articles/01/images
# Grayscale, no text. Data from scripts/demo73_out.json (scripts/demo73.py); the cover is an original composition.
import os, sys, json, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo73_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
def dashed(d, pts, fill, width=2, on=8, off=6):
    acc = 0; draw = True
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        seg = math.hypot(x1 - x0, y1 - y0); t = 0
        while t < seg:
            step = min((on if draw else off) - acc, seg - t)
            if draw:
                a = t / seg; b = (t + step) / seg
                d.line([x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b], fill=fill, width=width)
            t += step; acc += step
            if acc >= (on if draw else off): acc = 0; draw = not draw

# Cover: a branching tree of possible continuations drawn faintly; one path through it, the one a
# self-distilled model keeps, traced brightly.
random.seed(601)
im, d = new(6)
segs = []; path = []
def tree(x, y, ang, length, depth, on_path):
    if depth == 0 or length < 4: return
    x2 = x + length * math.cos(ang); y2 = y - length * math.sin(ang)
    segs.append((x, y, x2, y2, depth))
    if on_path: path.append((x, y, x2, y2))
    for i, k in enumerate((-1, 1)):
        tree(x2, y2, ang + k * (0.32 + random.random() * 0.18), length * (0.70 + random.random() * 0.08), depth - 1, on_path and i == 1)
tree(360, 470, math.pi / 2, 120, 9, True)
for (x, y, x2, y2, dep) in segs: d.line([x, y, x2, y2], fill=55 + dep * 4, width=max(1, dep // 3))
for (x, y, x2, y2) in path: d.line([x, y, x2, y2], fill=240, width=3)
im = im.filter(ImageFilter.GaussianBlur(0.4)); im.save(f'{OUT}/cover.png')

# KL fit: two-mode target with forward-KL and reverse-KL Gaussian fits.
im, d = new()
x0, x1, y0, y1 = 40, W - 40, H - 50, 40
g = np.linspace(-6, 6, 600)
N = lambda t, m, s: np.exp(-(t - m) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi))
p = 0.5 * N(g, -2.5, 0.7) + 0.5 * N(g, 2.5, 0.7)
f = D['kl_fit']['forward']; r = D['kl_fit']['reverse']
qf = N(g, f['mean'], f['sd']); qr = N(g, r['mean'], r['sd'])
top = max(p.max(), qr.max()) * 1.05
X = lambda t: x0 + (t + 6) / 12 * (x1 - x0); Y = lambda v: y0 - v / top * (y0 - y1)
d.line([x0, y0, x1, y0], fill=AX)
d.polygon([(X(g[0]), y0)] + [(X(t), Y(v)) for t, v in zip(g, p)] + [(X(g[-1]), y0)], fill=45)
d.line([(X(t), Y(v)) for t, v in zip(g, qf)], fill=MID, width=3)
d.line([(X(t), Y(v)) for t, v in zip(g, qr)], fill=HI, width=3)
im.save(f'{OUT}/kl.png')

# Kernel self-distillation: test error (bars) and effective dimensions (line) by round.
im, d = new()
KS = D['kernel_sd']; n = len(KS)
x0, x1, y0, y1 = 60, W - 60, H - 50, 40
emax = max(k['test_mse'] for k in KS) * 1.1; dmax = max(k['eff_dims'] for k in KS) * 1.1
d.line([x0, y0, x1, y0], fill=AX); d.line([x0, y0, x0, y1], fill=AX); d.line([x1, y0, x1, y1], fill=DIM)
bw = (x1 - x0) / n
best = min(range(n), key=lambda i: KS[i]['test_mse'])
for i, k in enumerate(KS):
    xa = x0 + i * bw + bw * 0.2; xb = x0 + (i + 1) * bw - bw * 0.2
    d.rectangle([xa, y0 - k['test_mse'] / emax * (y0 - y1), xb, y0], fill=HI if i == best else MID)
pts = [(x0 + (i + 0.5) * bw, y0 - k['eff_dims'] / dmax * (y0 - y1)) for i, k in enumerate(KS)]
dashed(d, pts, 110, width=3)
for (px, py) in pts: d.ellipse([px - 4, py - 4, px + 4, py + 4], outline=200, fill=BG, width=2)
im.save(f'{OUT}/kernel.png')

# arXiv counts by month, 2024-2026.
im, d = new()
M = D['arxiv_monthly']; ks = sorted(M)
x0, x1, y0, y1 = 40, W - 30, H - 50, 30
vmax = max(v['self_distillation_llm'] for v in M.values()) * 1.08
bw = (x1 - x0) / len(ks)
d.line([x0, y0, x1, y0], fill=AX)
for i, k in enumerate(ks):
    xa = x0 + i * bw + 2; xb = x0 + (i + 1) * bw - 2
    h1 = M[k]['self_distillation_llm'] / vmax * (y0 - y1); h2 = M[k]['on_policy_self_distillation'] / vmax * (y0 - y1)
    d.rectangle([xa, y0 - h1, xb, y0], outline=MID)
    if h2 > 0: d.rectangle([xa, y0 - h2, xb, y0], fill=HI)
for yr in range(1, 3):
    xx = x0 + yr * 12 * bw; d.line([xx, y0 + 4, xx, y0 + 14], fill=AX)
im.save(f'{OUT}/arxiv.png')

# Sharpening toy: entropy among correct strategies (left) and held-out pass@16 (right).
im, d = new()
S = D['sharpening']; steps = len(S['rl']['history'])
panels = [((50, 345), 'entropy_correct_bits', 2.4), ((395, 690), 'ood_pass16', 1.0)]
y0, y1 = H - 50, 40
styles = {'rl': ('solid', HI), 'star': ('dash', MID), 'self_distill': ('dot', 200)}
for (xa, xb), key, vmax in panels:
    d.line([xa, y0, xb, y0], fill=AX); d.line([xa, y0, xa, y1], fill=AX)
    for name, (sty, col) in styles.items():
        hist = S[name]['history']
        pts = [(xa + i / (steps - 1) * (xb - xa), y0 - h[key] / vmax * (y0 - y1)) for i, h in enumerate(hist)]
        if sty == 'solid': d.line(pts, fill=col, width=3)
        elif sty == 'dash': dashed(d, pts, col, width=3)
        else:
            for (px, py) in pts: d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=col)
            dashed(d, pts, col, width=1, on=3, off=5)
im.save(f'{OUT}/sharpen.png')

# Model collapse: replace vs accumulate (median sd by generation).
im, d = new()
C = D['collapse']; gens = C['replace']['gens']
x0, x1, y0, y1 = 60, W - 40, H - 50, 40
X = lambda gg: x0 + gg / gens[-1] * (x1 - x0); Y = lambda v: y0 - v / 1.1 * (y0 - y1)
d.line([x0, y0, x1, y0], fill=AX); d.line([x0, y0, x0, y1], fill=AX)
dashed(d, [(x0, Y(1.0)), (x1, Y(1.0))], DIM, width=1)
d.line([(X(gg), Y(v)) for gg, v in zip(gens, C['accumulate']['median_sd'])], fill=MID, width=3)
d.line([(X(gg), Y(v)) for gg, v in zip(gens, C['replace']['median_sd'])], fill=HI, width=3)
for gg, v in zip(gens, C['replace']['median_sd']): d.ellipse([X(gg) - 4, Y(v) - 4, X(gg) + 4, Y(v) + 4], fill=HI)
im.save(f'{OUT}/collapse.png')
print('ok')
