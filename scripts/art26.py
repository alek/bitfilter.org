# Figures for article 26 (GPU computing): python3 scripts/art26.py issues/1/articles/26/images
# Greyscale, no text. Experiment figures read scripts/gpu_data.json (gpu26.py).
import json, os, sys, math
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'gpu_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
x0, x1, yb, yt = 70, 680, 430, 40
def dashed(d, p0, p1, c=AX, step=14, w=4):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def axes(d): d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)

# Cover: big tensor-core block, a narrow memory channel, small units around.
im, d = new()
d.rectangle([60, 60, 470, 420], fill=HI)
for k in range(1, 8): d.line([(60, 60 + k * 45), (470, 60 + k * 45)], fill=0, width=4)
for k in range(1, 9): d.line([(60 + k * 45.5, 60), (60 + k * 45.5, 420)], fill=0, width=4)
d.rectangle([520, 60, 545, 420], outline=HI, width=5)
for k in range(9): d.rectangle([590, 64 + k * 40, 650, 88 + k * 40], outline=200, width=4)
im.save(f'{OUT}/cover.png')

# Operations per byte: BF16 filled, FP4 outlined (four-bit GPUs).
gpus = [('A100', 312, 2.039, None), ('H100', 989.5, 3.35, None), ('MI300X', 1307, 5.3, None), ('B200', 2500, 8, 10000), ('MI355X', 2500, 8, 10100), ('B300', 2500, 8, 15000)]
im, d = new(); axes(d)
Y = lambda v: yb - v / 2000 * (yb - yt)
for i, (n, bf, bw, fp4) in enumerate(gpus):
    xc = x0 + 60 + i * 100
    d.rectangle([xc - 28, Y(bf / bw), xc + 28, yb], fill=HI)
    if fp4: d.rectangle([xc - 28, Y(fp4 / bw), xc + 28, Y(bf / bw)], outline=HI, width=5)
im.save(f'{OUT}/ratio.png')

# Formats: outlier-channel error, raw filled vs rotated outlined.
A = [r for r in D['A'] if r['data'] == 'outlier channels']
im, d = new(); axes(d)
Ye = lambda v: yb - v / 0.2 * (yb - yt)
for i, r in enumerate(A):
    xc = x0 + 70 + i * 120
    d.rectangle([xc - 40, Ye(r['gemm_rel_err']), xc - 4, yb], fill=HI)
    d.rectangle([xc + 4, Ye(r['gemm_rel_err_rotated']), xc + 40, yb], outline=HI, width=5)
im.save(f'{OUT}/formats.png')

# Waves: busy share vs n; B200 solid, H100 dashed.
B = D['B']
im, d = new(); axes(d)
Xn = lambda n: x0 + 10 + (math.log2(n) - 10) / 4 * (x1 - x0 - 20); Yb = lambda v: yb - v * (yb - yt)
for g, dash in [('H100 SXM', True), ('B200', False)]:
    pts = [(Xn(r['n']), Yb(r['busy'])) for r in B if r['gpu'] == g]
    for p, q in zip(pts, pts[1:]):
        (dashed(d, p, q, HI, 10, 4) if dash else d.line([p, q], fill=HI, width=4))
im.save(f'{OUT}/waves.png')
print('figures written')
