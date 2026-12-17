# Figures for article 30 (introduction to mechanistic interpretability): python3 scripts/art30.py issues/2/articles/06/images
# Greyscale schematics, no text, no data.
import os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
new = lambda w=W, h=H: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (w, h), BG))
def dot(d, p, r=8, c=HI): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def ring(d, p, r=8, c=HI, w=4): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], outline=c, width=w)
def arrow(d, p, q, c=HI, w=5, hd=16):
    d.line([p, q], fill=c, width=w); t = math.atan2(q[1] - p[1], q[0] - p[0])
    for s in (-1, 1):
        u = t + math.pi + s * 0.45; d.line([q, (q[0] + hd * math.cos(u), q[1] + hd * math.sin(u))], fill=c, width=w)
def dashed(d, p0, p1, c=AX, step=14, w=4):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)

# Cover: a vertical residual stream with blocks reading from and writing to it, one path bright.
im, d = new(); random.seed(30)
d.rectangle([340, 20, 380, 460], fill=60)
for i in range(6):
    y = 50 + i * 70; side = -1 if i % 2 == 0 else 1
    bx = 360 + side * 170
    d.rectangle([bx - 70, y, bx + 70, y + 40], outline=MID, width=4, fill=30)
    c = HI if i in (1, 4) else DIM
    d.line([(360, y + 6), (bx - side * 70, y + 6)], fill=c, width=4)
    d.line([(bx - side * 70, y + 34), (360, y + 34)], fill=c, width=4)
d.rectangle([352, 20, 368, 460], fill=HI)
im.save(f'{OUT}/cover.png')

# Residual stream: embed at bottom, blocks add to the stream, unembed at top.
im, d = new()
d.line([(360, 450), (360, 40)], fill=HI, width=10); arrow(d, (360, 80), (360, 30), HI, 10, 24)
d.rectangle([300, 440, 420, 470], fill=MID)
for i, kind in enumerate(['attn', 'mlp', 'attn', 'mlp', 'attn']):
    y = 380 - i * 70; x = 520 if kind == 'mlp' else 180
    if kind == 'attn':
        for k in range(3): d.rectangle([x - 70 + k * 50, y - 18, x - 30 + k * 50, y + 18], outline=MID, width=4)
    else: d.rectangle([x - 70, y - 22, x + 70, y + 22], outline=MID, width=4, fill=40)
    s = 1 if x > 360 else -1
    d.line([(360, y + 14), (x - s * 75, y + 14)], fill=DIM, width=4)
    arrow(d, (x - s * 75, y - 14), (366 if s < 0 else 354, y - 14), HI, 4, 12)
    dot(d, (360, y - 14), 9)
im.save(f'{OUT}/residual.png')

# QK and OV: one head splits into a "where to look" circuit and a "what to move" circuit.
im, d = new()
src, dst = (120, 380), (600, 380)
for p in (src, dst): d.rectangle([p[0] - 40, p[1] - 40, p[0] + 40, p[1] + 40], outline=MID, width=5)
# QK: a bilinear score between destination and source, drawn as an arc above.
pts = [(src[0] + (dst[0] - src[0]) * t, 330 - 230 * math.sin(math.pi * t)) for t in [i / 40 for i in range(41)]]
for p, q in zip(pts, pts[1:]): dashed(d, p, q, MID, 10, 4)
# OV: a solid arrow carrying information from source to destination.
arrow(d, (src[0] + 45, 380), (dst[0] - 45, 380), HI, 7, 22)
for k in range(5): d.rectangle([300 + k * 26, 362, 316 + k * 26, 398], fill=HI if k == 2 else 90)
im.save(f'{OUT}/qkov.png')

# Patching: clean and corrupted runs as two columns of layers; one site copied across.
im, d = new()
for col, x in enumerate((200, 520)):
    for i in range(6):
        y = 410 - i * 66
        for j in range(4):
            c = MID if col == 0 else DIM
            d.rectangle([x - 100 + j * 52, y - 20, x - 60 + j * 52, y + 20], outline=c, width=4)
src = (200 - 100 + 2 * 52 + 20, 410 - 3 * 66); dst = (520 - 100 + 2 * 52 + 20, 410 - 3 * 66)
d.rectangle([src[0] - 20, src[1] - 20, src[0] + 20, src[1] + 20], fill=HI)
d.rectangle([dst[0] - 20, dst[1] - 20, dst[0] + 20, dst[1] + 20], fill=HI)
pts = [(src[0] + (dst[0] - src[0]) * t, src[1] - 120 * math.sin(math.pi * t)) for t in [i / 30 for i in range(31)]]
d.line(pts, fill=HI, width=5); arrow(d, pts[-3], dst[:1] + (dst[1] - 24,), HI, 5, 16)
for i in range(3, 6):
    y = 410 - i * 66; d.rectangle([dst[0] - 120, y - 30, dst[0] + 90, y + 30], outline=AX, width=2) if i == 5 else None
dot(d, (520, 40), 12)
im.save(f'{OUT}/patching.png')

# Induction: a token sequence "A B ... A" with the prediction "B"; previous-token head and induction head.
im, d = new()
xs = [80 + i * 70 for i in range(9)]
toks = [100, HI, 100, 100, 100, 100, 100, MID, None]
for i, x in enumerate(xs):
    if i == 8: ring(d, (x, 300), 26, HI, 5); continue
    c = HI if i in (0, 7) else (MID if i == 1 else 70)
    d.rectangle([x - 24, 276, x + 24, 324], fill=c)
# previous-token head: B attends to A (short arc below)
p = [(xs[1] - (xs[1] - xs[0]) * t, 330 + 50 * math.sin(math.pi * t)) for t in [i / 20 for i in range(21)]]
for a_, b_ in zip(p, p[1:]): dashed(d, a_, b_, MID, 8, 4)
# induction head: last A attends to B (long arc above), copies B forward
p = [(xs[7] - (xs[7] - xs[1]) * t, 270 - 170 * math.sin(math.pi * t)) for t in [i / 40 for i in range(41)]]
d.line(p, fill=HI, width=5)
arrow(d, (xs[7] + 30, 300), (xs[8] - 32, 300), HI, 5, 14)
im.save(f'{OUT}/induction.png')

# Clock: residues mod p placed on a circle at angle 2*pi*k*a/p; addition is rotation.
im, d = new(480, 480); c = (240, 240); R = 180; p = 23; k = 5
d.ellipse([c[0] - R, c[1] - R, c[0] + R, c[1] + R], outline=DIM, width=3)
for a_ in range(p):
    t = 2 * math.pi * k * a_ / p - math.pi / 2
    dot(d, (c[0] + R * math.cos(t), c[1] + R * math.sin(t)), 7, MID)
ta = 2 * math.pi * k * 3 / p - math.pi / 2; tb = (2 * math.pi * k * 7 / p) % (2 * math.pi)
arrow(d, c, (c[0] + R * .92 * math.cos(ta), c[1] + R * .92 * math.sin(ta)), HI, 6, 18)
arrow(d, c, (c[0] + R * .92 * math.cos(ta + tb), c[1] + R * .92 * math.sin(ta + tb)), HI, 6, 18)
arc = [(c[0] + R * .55 * math.cos(ta + tb * s), c[1] + R * .55 * math.sin(ta + tb * s)) for s in [i / 30 for i in range(31)]]
for a_, b_ in zip(arc, arc[1:]): dashed(d, a_, b_, HI, 8, 4)
dot(d, c, 9)
im.save(f'{OUT}/clock.png')

# Lens: rows are layers, a bar per layer for the probability of the final answer, rising late.
im, d = new()
d.line([(70, 430), (680, 430)], fill=AX, width=4); d.line([(70, 430), (70, 40)], fill=AX, width=4)
n = 12
for i in range(n):
    x = 90 + i * 49; v = 1 / (1 + math.exp(-(i - 7.5) * 1.1))
    d.rectangle([x, 430 - v * 370, x + 34, 430], fill=HI if i >= 8 else MID)
im.save(f'{OUT}/lens.png')
print('figures written')
