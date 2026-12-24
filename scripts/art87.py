# Figures for article 7.02: python3 scripts/art87.py issues/7/articles/02/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo87_out.json and the
# modules built by scripts/demo87_build.mjs.
import os, sys, json, datetime as dt
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo87_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: the 272 bytes of the matrix-multiply module (scripts/demo87_cache/wasm/matmul.wasm) as a grid, one square
# per byte, brightness by byte value, read left to right from the magic number "\0asm" at the top left.
b = open(f'{HERE}/demo87_cache/wasm/matmul.wasm', 'rb').read()
cols = 24; rows = (len(b) + cols - 1) // cols
im, d = new(8)
s = min(W / cols, H / rows); x0 = (W - cols * s) / 2; y0 = (H - rows * s) / 2
for k, v in enumerate(b):
    r, c = divmod(k, cols)
    shade = 60 + int(v / 255 * 195)
    d.rectangle([x0 + c * s + 1, y0 + r * s + 1, x0 + (c + 1) * s - 2, y0 + (r + 1) * s - 2], fill=shade)
im.save(f'{OUT}/cover.png')

# Proposal phases over time: one row per proposal tracked in WebAssembly/proposals (oldest first), from the date it
# was first listed to the end of 2026; brightness rises with phase (1 dim ... 5 or finished brightest).
CENS = {'2018-10-16', '2019-12-06'}
props = [p for p in D['phases']['proposals'] if not p['key'].endswith('.md') and not p['key'].isdigit() and p['key'] not in ('spec', 'mvp')]
t0 = dt.date(2018, 10, 1); t1 = dt.date(2026, 12, 31)
X = lambda s: 30 + (W - 60) * (dt.date.fromisoformat(s) - t0).days / (t1 - t0).days
im, d = new(0)
rh = (H - 30) / len(props)
shade = {0: 35, 1: 70, 2: 110, 3: 150, 4: 195, 5: 245}
for j, p in enumerate(props):
    ev = sorted((v, int(k)) for k, v in p['first'].items())
    y = 15 + j * rh
    for i, (date, ph) in enumerate(ev):
        end = ev[i + 1][0] if i + 1 < len(ev) else ('2026-12-31' if p['now'] is not None else date)
        if end == date and p['now'] is None:   # dropped from the list: a short stub
            end = (dt.date.fromisoformat(date) + dt.timedelta(days=60)).isoformat()
        d.rectangle([X(date), y + 1, max(X(end), X(date) + 2), y + rh - 1], fill=shade[ph])
for yr in range(2019, 2027):
    x = X(f'{yr}-01-01'); d.line([(x, 8), (x, H - 8)], fill=28)
im.save(f'{OUT}/phases.png')

# Compiler tiers: time per multiplication of two 160x160 matrices, first 30 runs, for dynamic tiering (bright),
# Liftoff only (middle) and the optimizing compiler only (dim), on a log time axis.
import math
T = D['tiers']; names = ['optimizing only', 'Liftoff only', 'dynamic tiering (default)']
allv = [v for n in names for v in T[n]]; lo, hi = math.log(min(allv) * 0.8), math.log(max(allv) * 1.2)
Y = lambda v: H - 30 - (H - 60) * (math.log(v) - lo) / (hi - lo)
im, d = new(0)
for g in (2, 5, 10, 20):
    if min(allv) * 0.8 < g < max(allv) * 1.2: d.line([(40, Y(g)), (W - 20, Y(g))], fill=32)
for n, c, w in zip(names, (95, 160, 245), (3, 3, 5)):
    v = T[n]; xs = [40 + (W - 70) * i / (len(v) - 1) for i in range(len(v))]
    d.line(list(zip(xs, [Y(t) for t in v])), fill=c, width=w)
    for x, t in zip(xs, v): d.ellipse([x - 4, Y(t) - 4, x + 4, Y(t) + 4], fill=c)
im.save(f'{OUT}/tiers.png')

# Bounds checks: best-of-15 time for the throughput-bound scan (top group) and the latency-bound random walk over
# 32 KiB (bottom group), one bar per configuration, in the order of the caption.
B = D['bounds']; confs = ['mem32 no checks (unsafe)', 'mem32 guard regions', 'mem32 explicit checks', 'mem64 guard regions', 'mem64 explicit checks']
im, d = new(0)
mx = max(B[g][c]['min'] for g in ('scan 32 KiB', 'random 32 KiB') for c in confs) * 1.1
bh = 30; y = 40
for g in ('scan 32 KiB', 'random 32 KiB'):
    for i, c in enumerate(confs):
        v = B[g][c]['min']; shade_ = 245 if 'guard' in c and 'mem32' in c else (200 if 'unsafe' in c else 120)
        d.rectangle([40, y, 40 + (W - 80) * v / mx, y + bh - 6], fill=shade_)
        y += bh
    y += 40
d.line([(40, 20), (40, H - 20)], fill=120)
im.save(f'{OUT}/bounds.png')

# The Community Group by year, 2017-2026: meetings with written notes (bars, left) and recorded five-point polls
# (bright dots).
M = D['meetings']; ys = sorted(M, key=int); P = D['polls']['by_year']
im, d = new(0)
mxm = max(M[y]['meetings'] for y in ys); mxp = max(P.values())
bw = (W - 80) / len(ys)
for j, y in enumerate(ys):
    x = 40 + j * bw
    h = (H - 70) * M[y]['meetings'] / mxm
    d.rectangle([x + bw * 0.2, H - 30 - h, x + bw * 0.8, H - 30], fill=90)
    p = P.get(str(y), 0); py = H - 30 - (H - 70) * p / mxp
    d.ellipse([x + bw / 2 - 8, py - 8, x + bw / 2 + 8, py + 8], fill=245)
d.line([(30, H - 30), (W - 30, H - 30)], fill=120)
im.save(f'{OUT}/meetings.png')
print('figures written to', OUT)
