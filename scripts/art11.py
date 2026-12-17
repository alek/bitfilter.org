# Figures for article 11 (transformer alternatives): python3 scripts/art11.py issues/11/images
# Experiment charts read scripts/archrun.json when it exists.
import json, math, os, sys
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245

def dashed(d, pts, fill, width, on=7, off=6):
    acc, draw = 0.0, True
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1); t = 0.0
        while t < L:
            step = min((on if draw else off) - acc, L - t)
            a = (x1 + (x2 - x1) * t / L, y1 + (y2 - y1) * t / L); t += step
            b = (x1 + (x2 - x1) * t / L, y1 + (y2 - y1) * t / L)
            if draw: d.line([a, b], fill=fill, width=width)
            acc += step
            if acc >= (on if draw else off) - 1e-9: acc, draw = 0.0, not draw

def marker(d, kind, x, y, r=8, fill=HI):
    if kind == 'square': d.rectangle([x - r, y - r, x + r, y + r], fill=fill)
    elif kind == 'cross':
        d.line([(x - r, y - r), (x + r, y + r)], fill=fill, width=3); d.line([(x - r, y + r), (x + r, y - r)], fill=fill, width=3)
    else: d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], outline=fill, width=3)

# Cover: the causal decay mask of a linear recurrence, drawn as a halftone of dots whose size fades away from the diagonal.
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
n, s = 40, 11.5; x0, y0 = 130, 10
for i in range(n):
    for j in range(i + 1):
        k = i - j; v = 0.93 ** k
        if (i // 8) == (j // 8): v = max(v, .55)  # chunks on the diagonal are computed exactly
        r = 5.2 * math.sqrt(v)
        if r > .9:
            cx, cy = x0 + j * s + s / 2, y0 + i * s + s / 2
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=HI)
im.save(f'{OUT}/cover.png')

# Memory carried per sequence against context length: full attention, hybrids and a pure recurrence.
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
lx0, lx1 = math.log2(1024), math.log2(1048576)
X = lambda t: 60 + 630 * (math.log2(t) - lx0) / (lx1 - lx0)
Y = lambda g: 440 - 400 * g / 128
d.line([(60, 440), (695, 440)], fill=AX, width=2); d.line([(60, 40), (60, 440)], fill=AX, width=2)
for g in (32, 64, 96, 128):
    for xx in range(60, 695, 10): d.line([(xx, Y(g)), (xx + 3, Y(g))], fill=DIM)
for t in (4096, 32768, 131072, 1048576):
    d.line([(X(t), 440), (X(t), 450)], fill=AX, width=2)
ts = [2 ** e for e in range(10, 21)] + [1048576]
kib = {'full': 128, 'h31': 32, 'h71': 16}
d.line([(X(t), Y(t * kib['full'] / 2 ** 20)) for t in ts], fill=HI, width=5)
dashed(d, [(X(t), Y(t * kib['h31'] / 2 ** 20)) for t in ts], HI, 4)
dashed(d, [(X(t), Y(t * kib['h71'] / 2 ** 20)) for t in ts], MID, 3, 2, 5)
d.line([(X(1024), Y(.07) - 3), (X(1048576), Y(.07) - 3)], fill=MID, width=3)
for t in (1024, 32768, 1048576): marker(d, 'ring', X(t), Y(.07) - 3, 6, MID)
im.save(f'{OUT}/memory.png')

# Chunkwise training: exact attention-like blocks on the diagonal, everything older carried by a state passed between chunks.
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
N, C, s = 24, 6, 17; x0, y0 = 150, 30
for i in range(N):
    for j in range(i + 1):
        cx, cy = x0 + j * s, y0 + i * s
        if i // C == j // C: d.rectangle([cx + 1, cy + 1, cx + s - 2, cy + s - 2], fill=HI)
        else:
            d.rectangle([cx + 1, cy + 1, cx + s - 2, cy + s - 2], outline=DIM, width=1)
for c in range(N // C - 1):
    a = (x0 + (c + 1) * C * s - 4, y0 + (c + 1) * C * s - s * 2)
    b = (x0 + (c + 1) * C * s + 8, y0 + (c + 1) * C * s + 6)
    d.rectangle([a[0] + 18, a[1] - 10, a[0] + 52, a[1] + 24], outline=HI, width=3)  # the state box for chunk c
    d.line([(a[0] + 35, a[1] + 24), (b[0] + 20, b[1] + 22)], fill=HI, width=3)
im.save(f'{OUT}/chunk.png')

# Layer stacks: token-mixing layers of production models, top to bottom. Solid = full or sparse softmax attention, outline = linear or SSM layer, half = parallel heads.
def pattern(name):
    if name == 'Transformer': return 'A' * 40
    if name == 'Qwen3.5': return 'LLLA' * 15
    if name == 'Kimi K3': return ''.join('A' if (i % 4 == 3 and i // 4 < 24) else 'L' for i in range(93))
    if name == 'Nemotron-H 56B': return ''.join('A' if int((i + 1) * 10 / 64) != int(i * 10 / 64) else 'L' for i in range(64))
    if name == 'Granite 4.0': return ('L' * 9 + 'A') * 4
    if name == 'MiniMax-01': return ('L' * 7 + 'A') * 10
    if name == 'Falcon-H1': return 'P' * 44
    if name == 'Mamba-3, RWKV-7': return 'L' * 40
NAMES = ['Transformer', 'Qwen3.5', 'Kimi K3', 'Nemotron-H 56B', 'Granite 4.0', 'MiniMax-01', 'Falcon-H1', 'Mamba-3, RWKV-7']
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
for c, name in enumerate(NAMES):
    p = pattern(name); h = 440 / len(p); x = 22 + c * 88; w = 62
    for i, t in enumerate(p):
        y = 20 + i * h; g = max(1, h * .28)
        if t == 'A': d.rectangle([x, y, x + w, y + h - g], fill=HI)
        elif t == 'L': d.rectangle([x + 3, y, x + w - 3, y + h - g], outline=DIM + 20, width=1)
        else:
            d.rectangle([x, y, x + w // 2 - 2, y + h - g], fill=HI); d.rectangle([x + w // 2 + 2, y, x + w, y + h - g], outline=DIM + 20, width=1)
im.save(f'{OUT}/stacks.png')

# Experiment charts
J = os.path.join(os.path.dirname(__file__), 'archrun.json')
if os.path.exists(J):
    R = json.load(open(J)); M = {'Pythia-160m': 'square', 'Mamba-130m': 'cross', 'RWKV-4-169m': 'ring'}
    def acc_chart(key, fname):
        im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
        ks = sorted(int(k) for k in R['Pythia-160m'][key]); lo, hi = math.log2(ks[0]), math.log2(ks[-1])
        X = lambda k: 70 + 600 * (math.log2(k) - lo) / (hi - lo); Y = lambda a: 430 - 390 * a
        d.line([(60, 430), (690, 430)], fill=AX, width=2); d.line([(60, 40), (60, 430)], fill=AX, width=2)
        for a in (.25, .5, .75, 1):
            for xx in range(60, 690, 10): d.line([(xx, Y(a)), (xx + 3, Y(a))], fill=DIM)
        for name, mk in M.items():
            pts = [(X(k), Y(R[name][key][str(k)])) for k in ks]
            (d.line(pts, fill=HI, width=3) if mk == 'square' else dashed(d, pts, HI if mk == 'cross' else MID, 3, *((7, 6) if mk == 'cross' else (2, 5))))
            for x, y in pts: marker(d, mk, x, y, 7, HI if mk != 'ring' else MID)
        im.save(f'{OUT}/{fname}.png')
    acc_chart('copy', 'copy'); acc_chart('recall', 'recall')
    if 'loss' in R['Pythia-160m']:
        im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
        keys = list(R['Pythia-160m']['loss']); mids = [(int(k.split('-')[0]) + int(k.split('-')[1])) / 2 for k in keys]
        vals = [v for n in M for v in R[n]['loss'].values()]; lo_v, hi_v = min(vals) - .1, 4.2  # Pythia past its 2,048 positions goes off the top
        X = lambda m: 70 + 600 * (math.log2(m) - math.log2(mids[0])) / (math.log2(mids[-1]) - math.log2(mids[0]))
        Y = lambda v: 430 - 390 * (min(v, hi_v) - lo_v) / (hi_v - lo_v)
        d.line([(60, 430), (690, 430)], fill=AX, width=2); d.line([(60, 40), (60, 430)], fill=AX, width=2)
        for t in (1024, 2048):
            for yy in range(40, 430, 10): d.line([(X(t), yy), (X(t), yy + 3)], fill=DIM)
        for name, mk in M.items():
            pts = [(X(m), Y(R[name]['loss'][k])) for m, k in zip(mids, keys)]
            (d.line(pts, fill=HI, width=3) if mk == 'square' else dashed(d, pts, HI if mk == 'cross' else MID, 3, *((7, 6) if mk == 'cross' else (2, 5))))
            for x, y in pts: marker(d, mk, x, y, 7, HI if mk != 'ring' else MID)
        im.save(f'{OUT}/loss.png')
print('done')
