# Figures for article 3.03: python3 scripts/art39.py issues/3/articles/03/images
# Greyscale, no text. Data from scripts/demo39_out.json (measured on an Apple M4 GPU, and models).
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo39_out.json'))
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

# Cover: a warp of 32 lanes reading a row of memory; lanes fan into contiguous cells (coalesced).
im, d = new()
for i in range(32):
    x0 = 40 + i * 20; d.rectangle([x0, 70, x0 + 12, 110], fill=MID)
    x1 = 120 + i * 15; d.rectangle([x1, 360, x1 + 11, 400], fill=HI)
    d.line([(x0 + 6, 110), (x1 + 5, 360)], fill=DIM + 30, width=2)
for k in range(48): d.rectangle([60 + k * 13, 420, 60 + k * 13 + 8, 430], fill=DIM)
im.save(f'{OUT}/cover.png')

# Coalescing: achieved GB/s against stride 1..32 (bars), measured on the M4 GPU.
im, d = new(); frame(d)
C = D['coalesce']; ks = list(C); top = 100; fy = lambda v: 430 - v / top * 380
hgrid(d, [fy(v) for v in (25, 50, 75, 100)])
for i, k in enumerate(ks):
    x = 100 + i * 100; d.rectangle([x, fy(C[k]), x + 60, 430], fill=HI if i == 0 else MID)
im.save(f'{OUT}/coalesce.png')

# Matmul ladder: GFLOP/s for naive, threadgroup tiles, simdgroup matrix units, the vendor library (log scale).
im, d = new(); frame(d)
R = D['matmul']['rows']; vals = [r['gflops'] for r in R.values()]
fy = lambda v: 430 - (math.log10(v) - 2) / 1.6 * 380        # 100 .. ~4000 GFLOP/s
hgrid(d, [fy(v) for v in (200, 500, 1000, 2000)])
for i, v in enumerate(vals):
    x = 110 + i * 140; d.rectangle([x, fy(v), x + 80, 430], fill=HI if i == len(vals) - 1 else MID)
im.save(f'{OUT}/matmul.png')

# Roofline (log-log): attainable FLOP/s = min(peak, AI * bandwidth) for H100, B200, MI300X and the M4.
# Dots: arithmetic intensity of GEMM tiles of growing size (BF16), placed on the H100 roof.
im, d = new(); frame(d)
roofs = [(989e12, 3.35e12, MID), (2250e12, 8e12, HI), (1307e12, 5.3e12, DIM + 40), (4.3e12, 120e9, DIM + 10)]
fx = lambda ai: 60 + (math.log10(ai) + 0) / 4 * 630            # AI 1 .. 10,000 FLOP/byte
fy = lambda f: 430 - (math.log10(f) - 10) / 6 * 390            # 1e10 .. 1e16 FLOP/s
for pk, bw, c in roofs:
    pts = []
    for k in range(0, 401):
        ai = 10 ** (k / 100); pts.append((fx(ai), fy(min(pk, ai * bw))))
    d.line(pts, fill=c, width=4)
for name, ai in D['tile_ai'].items():
    dot(d, (fx(ai), fy(min(989e12, ai * 3.35e12))), 8, HI)
im.save(f'{OUT}/roofline.png')

# Shared-memory banks: a 32x32 float tile; left, unpadded: a column read lands in one bank (bright column);
# right, padded to 33: the same column is spread across all 32 banks (diagonal of bright cells).
im, d = new()
for side, pad in ((0, 32), (1, 33)):
    x0 = 40 + side * 350; cs = 9
    for r in range(32):
        for c in range(32):
            bank = (r * pad + c) % 32
            hit = (c == 5)
            col = HI if hit else (DIM + (bank % 4) * 12)
            d.rectangle([x0 + c * cs, 60 + r * 11, x0 + c * cs + cs - 2, 60 + r * 11 + 9], fill=col)
    # bank histogram for the column read
    banks = [(r * pad + 5) % 32 for r in range(32)]
    for b in range(32):
        n = banks.count(b); d.rectangle([x0 + b * cs, 450 - n * 2, x0 + b * cs + cs - 2, 450], fill=MID)
im.save(f'{OUT}/banks.png')
print('ok', sorted(os.listdir(OUT)))
