# Figures for article 3.08: python3 scripts/art44.py issues/3/articles/08/images
# Greyscale, no text. Data from scripts/demo44_out.json.
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo44_out.json'))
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

# Cover: a column of storage blocks on the left, many thin parallel lanes fanning out to a grid of compute tiles.
im, d = new()
for j in range(10): d.rectangle([60, 40 + j * 40, 170, 40 + j * 40 + 28], fill=MID if j % 3 else HI)
for i in range(6):
    for j in range(6): d.rectangle([470 + i * 36, 120 + j * 40, 470 + i * 36 + 26, 120 + j * 40 + 28], fill=DIM if (i + j) % 4 else HI)
for j in range(10):
    for i in range(4):
        y0 = 54 + j * 40; y1 = 134 + ((j * 4 + i) % 6) * 40
        dashed(d, (175, y0), (465, y1), MID if i % 2 else DIM + 30, 10, 2)
im.save(f'{OUT}/cover.png')

# Laptop SSD: random 4 KiB IOPS against queue depth (1, 4, 16, 64), bars; dots: p99 latency (log, right).
im, d = new(); frame(d)
R = D['ssd']['random 4 KiB, uncached']; qds = list(R)
top = 60000; fy = lambda v: 430 - v / top * 380
hgrid(d, [fy(v) for v in (15000, 30000, 45000, 60000)])
for i, q in enumerate(qds):
    x = 110 + i * 150; d.rectangle([x, fy(R[q]['iops']), x + 80, 430], fill=MID)
    ly = 430 - (math.log10(R[q]['p99_us']) - 2) / 2 * 380
    dot(d, (x + 40, ly), 10, HI)
im.save(f'{OUT}/ssd.png')

# Write amplification (log scale 1..200), one bar per design.
im, d = new(); frame(d)
WA = D['wa']; keys = list(WA)
fy = lambda v: 430 - math.log10(v) / math.log10(200) * 380
hgrid(d, [fy(v) for v in (2, 10, 50, 200)])
for i, k in enumerate(keys):
    x = 80 + i * 76; v = WA[k]
    d.rectangle([x, fy(v), x + 48, 430], fill=HI if 'Tiered' in k else (MID if 'Leveled' in k else DIM + 30))
im.save(f'{OUT}/wa.png')

# Erasure codes: storage overhead (x, 0..2) vs probability of data loss per PB-year (y, log 1e-18..1e-6).
im, d = new(); frame(d)
E = D['ec']['rows']
fx = lambda o: 60 + o / 2.1 * 630; fy = lambda p: 430 - (math.log10(max(p, 1e-18)) + 18) / 12 * 380
hgrid(d, [fy(10 ** e) for e in (-15, -12, -9, -6)])
for r in E: dot(d, (fx(r['overhead']), fy(r['p_loss_per_pb_year_declustered'])), 12 if r['k'] > 30 else 9, HI if r['k'] > 30 else MID)
im.save(f'{OUT}/ec.png')

# Media: dollars per TB (x, log) against GB/s per TB (y, log). HBM drawn at the right edge as unpriced.
im, d = new(); frame(d)
M = D['media']
fx = lambda c: 60 + (math.log10(c) - 1) / 3 * 600
fy = lambda b: 430 - (math.log10(b) + 2.5) / 7.5 * 380
hgrid(d, [fy(10 ** e) for e in (-2, 0, 2, 4)])
for m in M:
    if m['usd_per_tb'] is None: dashed(d, (60, fy(m['gbs_per_tb'])), (690, fy(m['gbs_per_tb'])), HI, 14, 3); continue
    dot(d, (fx(m['usd_per_tb']), fy(m['gbs_per_tb'])), 12, MID if 'DRAM' not in m['name'] else HI)
im.save(f'{OUT}/media.png')

# Index lookup latency on disaggregated memory, five designs (bars, microseconds, 0..12).
im, d = new(); frame(d)
L = D['lookup']['rows']; fy = lambda v: 430 - v / 12 * 380
hgrid(d, [fy(v) for v in (3, 6, 9, 12)])
for i, (n, us, rt) in enumerate(L):
    x = 100 + i * 120; d.rectangle([x, fy(us), x + 70, 430], fill=DIM + 30 if rt > 1 else (HI if 'cached' in n else MID))
im.save(f'{OUT}/lookup.png')
print('ok', sorted(os.listdir(OUT)))
