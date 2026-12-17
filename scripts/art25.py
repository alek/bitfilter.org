# Figures for article 25 (CPUs for AI): python3 scripts/art25.py issues/25/images
# Greyscale, no text. Measurement figures read scripts/cpu_data.json (cpu25.py).
import json, os, sys, math
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'cpu_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
x0, x1, yb, yt = 70, 680, 430, 40
def dashed(d, p0, p1, c=AX, step=14, w=4):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def poly(d, pts, c=HI, w=5, dash=False):
    for p, q in zip(pts, pts[1:]):
        if dash: dashed(d, p, q, c, 12, w)
        else: d.line([p, q], fill=c, width=w)
def axes(d): d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
def dot(d, p, r=8, c=HI): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def ring(d, p, r=10, c=HI): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], outline=c, width=4)
def sq(d, p, r=8, c=HI): d.rectangle([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def lx(v, lo, hi): return x0 + (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (x1 - x0)
def ly(v, lo, hi): return yb - (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (yb - yt)

# Cover: a die. Grid of cores (outlined squares), a big matrix block (filled), memory channels as bars on two edges.
im, d = new()
d.rectangle([110, 40, 610, 440], outline=220, width=5)
for r in range(4):
    for c in range(4):
        x, y = 150 + c * 70, 80 + r * 70
        d.rectangle([x, y, x + 52, y + 52], outline=210, width=4)
        d.rectangle([x + 14, y + 14, x + 38, y + 38], fill=200)
d.rectangle([450, 80, 580, 400], fill=HI)
for k in range(8):
    d.line([(462, 100 + k * 38), (568, 100 + k * 38)], fill=0, width=4)
for k in range(6):
    d.rectangle([40, 70 + k * 62, 90, 100 + k * 62], fill=HI)
    d.rectangle([630, 70 + k * 62, 680, 100 + k * 62], fill=HI)
im.save(f'{OUT}/cover.png')

# Bandwidth per socket: shipping filled, announced outlined.
vals = [(576, 1), (546, 1), (537.6, 1), (512, 1), (844.8, 1), (588, 1), (1200, 0), (1600, 0)]
im, d = new(); axes(d)
Y = lambda v: yb - v / 1650 * (yb - yt)
for i, (v, ship) in enumerate(vals):
    xc = x0 + 50 + i * 75
    if ship: d.rectangle([xc - 24, Y(v), xc + 24, yb], fill=HI)
    else: d.rectangle([xc - 24, Y(v), xc + 24, yb], outline=HI, width=5)
im.save(f'{OUT}/bandwidth.png')

# GEMV time vs threads for four formats.
G = D['A']['gemv']['results']; th = [1, 2, 4, 6, 8, 10]
im, d = new(); axes(d)
X = lambda t: x0 + 30 + (t - 1) / 9 * (x1 - x0 - 60); Yg = lambda ms: yb - ms / 9 * (yb - yt)
for f, mk, dash in [('fp32', 'sq', False), ('fp16', 'ring', False), ('int8', 'dot', False), ('int4', 'dot', True)]:
    pts = [(X(t), Yg(next(r['ms'] for r in G if r['format'] == f and r['threads'] == t))) for t in th]
    poly(d, pts, HI, 5, dash)
    for p in pts: (sq if mk == 'sq' else ring if mk == 'ring' else dot)(d, p, 7 if mk != 'ring' else 9)
im.save(f'{OUT}/gemv.png')

# Batch roofline: GFLOP/s vs batch, log-log; dashed perfect scaling from batch 1.
B = D['B']
im, d = new(); axes(d)
Xb = lambda b: lx(b, 0.8, 2600); Yb = lambda g: ly(g, 20, 2000)
g1 = B[0]['GFLOPs']
dashed(d, (Xb(1), Yb(g1)), (Xb(2000 / g1), Yb(2000)), MID)
pts = [(Xb(r['batch']), Yb(r['GFLOPs'])) for r in B]
poly(d, pts, HI, 5)
for p in pts: dot(d, p, 7)
im.save(f'{OUT}/batch.png')

# Ollama decode vs CPU threads; GPU dashed line.
C = {r['setting']: r for r in D['C']}
im, d = new(); axes(d)
tl = [1, 2, 4, 6, 10]
Xo = lambda t: x0 + 40 + tl.index(t) / 4 * (x1 - x0 - 80); Yo = lambda v: yb - v / 16 * (yb - yt)
dashed(d, (x0, Yo(C['gpu']['decode_tps'])), (x1, Yo(C['gpu']['decode_tps'])), HI, 16, 5)
pts = [(Xo(t), Yo(C[f'cpu{t}']['decode_tps'])) for t in tl]
poly(d, pts, HI, 5)
for p in pts: dot(d, p, 9)
im.save(f'{OUT}/ollama.png')
print('figures written')
