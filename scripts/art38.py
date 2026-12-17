# Figures for article 3.02: python3 scripts/art38.py issues/3/articles/02/images
# Greyscale, no text. Data from scripts/demo38_out.json.
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f'{HERE}/demo38_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def frame(d, x0=60, x1=690, y0=430, y1=40):
    d.line([(x0, y0), (x1, y0)], fill=AX, width=4); d.line([(x0, y0), (x0, y1)], fill=AX, width=4)
def hgrid(d, ys, x0=60, x1=690):
    for y in ys: d.line([(x0 - 10, y), (x0, y)], fill=AX, width=3); dashed(d, (x0 + 5, y), (x1, y), 40, 12, 1)
def dot(d, p, r, c): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def poly(d, pts, c, w=5):
    d.line(pts, fill=c, width=w, joint='curve')
    for p in pts: dot(d, p, w + 2, c)

# Cover: a grid of cache blocks; a few lit blocks leak a thin trail of dots toward the edge.
im, d = new()
for i in range(14):
    for j in range(8):
        lit = (i * 7 + j * 3) % 11 == 0
        d.rectangle([60 + i * 44, 70 + j * 44, 60 + i * 44 + 34, 70 + j * 44 + 34], fill=HI if lit else (DIM if (i + j) % 2 else 50))
        if lit:
            for k in range(1, 7): dot(d, (60 + i * 44 + 17 + k * 9, 70 + j * 44 + 17 - k * 6), 3, MID)
im.save(f'{OUT}/cover.png')

# Timing: accuracy of telling a hit from a miss against probes averaged (1..64, log2 x), 0.5..1.0.
im, d = new(); frame(d)
T = D['timing']; ns = T['ns']
fx = lambda n: 80 + math.log2(n) / 6 * 590
fy = lambda a: 430 - (a - 0.5) / 0.5 * 380
hgrid(d, [fy(a) for a in (0.6, 0.7, 0.8, 0.9, 1.0)])
for key, c, w in (('long prefix, ratio 0.22', HI, 5), ('medium, ratio 0.8', MID, 5), ('short prefix, ratio 0.97', DIM + 40, 4), ('salted (no shared entry)', DIM, 3)):
    poly(d, [(fx(n), fy(a)) for n, a in zip(ns, T['curves'][key])], c, w)
im.save(f'{OUT}/timing.png')

# Isolation: share of prompt tokens served from cache under four sharing scopes.
im, d = new(); frame(d)
hit = D['isolation']['hit']; vals = list(hit.values())
fy = lambda v: 430 - v * 380
hgrid(d, [fy(v) for v in (0.25, 0.5, 0.75, 1.0)])
for i, v in enumerate(vals):
    x = 110 + i * 148; d.rectangle([x, fy(v), x + 84, 430], fill=[HI, HI, MID, DIM + 40][i])
im.save(f'{OUT}/isolation.png')

# Plaintext: match accuracy of a stored layer-0 row against the vocabulary, seven conditions.
im, d = new(); frame(d)
P = D['plaintext']; keys = [k for k in P if k != 'chance']
fy = lambda v: 430 - v * 380
hgrid(d, [fy(v) for v in (0.25, 0.5, 0.75, 1.0)])
bw = 560 / len(keys)
for i, k in enumerate(keys):
    x = 90 + i * bw; v = max(P[k], 0.004)
    d.rectangle([x, fy(v), x + bw * 0.6, 430], fill=DIM + 30 if 'secret' in k else (MID if 'noise' in k else HI))
im.save(f'{OUT}/plaintext.png')

# Context: relative difference of a chunk's KV computed after prefix A vs prefix B (bright) and
# vs the chunk alone (mid), by layer 0..3.
im, d = new(); frame(d)
C = D['context']['layers']
fy = lambda v: 430 - v / 0.5 * 380
hgrid(d, [fy(v) for v in (0.1, 0.2, 0.3, 0.4, 0.5)])
for i, row in enumerate(C):
    x = 120 + i * 150
    d.rectangle([x, fy(row['a_vs_b']), x + 50, 430], fill=HI)
    d.rectangle([x + 60, fy(row['a_vs_alone']), x + 110, 430], fill=MID)
im.save(f'{OUT}/context.png')
print('ok', sorted(os.listdir(OUT)))
