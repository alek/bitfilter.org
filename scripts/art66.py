# Figures for article 5.06: python3 scripts/art66.py issues/5/articles/06/images
# Grayscale, no text (captions carry the labels). Data from scripts/demo66_out.json (scripts/demo66.py).
import os, sys, json, math
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo66_out.json'))
W, H = 720, 480
BG, GRID, DIM, MID, HI = 0, 34, 70, 160, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
def dashed(d, p0, p1, fill, w=1, on=6, off=5):
    (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0); n = int(L // (on + off)) + 1
    for i in range(n):
        a = i * (on + off) / L; b = min(1, (i * (on + off) + on) / L)
        d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)], fill=fill, width=w)

# Cover: a 36 x 24 grid of processing elements caught mid-computation. Operands enter skewed from the
# left and top, so the active PEs form an anti-diagonal band (the wavefront); PEs behind it hold partial
# sums (mid gray), PEs ahead of it are idle (dark).
im, d = new(6)
cols, rows, s, g = 36, 24, 14, 5
x0 = (W - cols * (s + g)) // 2; y0 = (H - rows * (s + g)) // 2
t = 30
for r in range(rows):
    for c in range(cols):
        k = t - r - c
        if 0 <= k < 6: v = 250 - 28 * k
        elif k >= 6: v = 92 + min(40, k)
        else: v = 22
        x, y = x0 + c * (s + g), y0 + r * (s + g)
        d.rectangle([x, y, x + s, y + s], fill=v)
for r in range(rows):                                   # operands waiting at the left edge
    for q in range(1, 3):
        if t - r - (-q) < 6 and t - r + q >= 0: pass
im.save(f'{OUT}/cover.png')

# Roofline, log-log: x arithmetic intensity 0.1 to 10,000 FLOP/byte, y 1 to 20,000 TFLOPS.
R = D['roof']; xs = R['x']
im, d = new()
X0, X1, Y0, Y1 = 40, W - 20, 20, H - 30
def X(v): return X0 + (X1 - X0) * (math.log10(v) + 1) / 5
def Y(v): return Y1 - (Y1 - Y0) * (math.log10(max(v, 1)) / math.log10(20000))
for e in range(-1, 5): d.line([X(10 ** e), Y0, X(10 ** e), Y1], fill=GRID)
for e in range(0, 5): d.line([X0, Y(10 ** e), X1, Y(10 ** e)], fill=GRID)
for v in (2, 128): dashed(d, (X(v), Y0), (X(v), Y1), 110)          # decode batch 1 and batch 64, 8-bit
order = ['MTIA v2', 'RNGD', 'Gaudi 3', 'Trainium3', 'H100 SXM', 'TPU7x (Ironwood)', 'MI355X', 'B300 (GB300)']
shades = [60, 85, 105, 125, 150, 180, 210, 245]
for name, sh in zip(order, shades):
    ys = R['chips'][name]['y']
    d.line([(X(x), Y(y)) for x, y in zip(xs, ys)], fill=sh, width=3 if sh > 200 else 2)
im.save(f'{OUT}/roof.png')

# Decode: tokens per second per chip versus batch size (log-log), 70B model, 8-bit, 4,096-token context.
dc = D['decode']; bs = dc['batches']
im, d = new()
X0, X1, Y0, Y1 = 40, W - 20, 20, H - 30
def XB(b): return X0 + (X1 - X0) * math.log2(b) / math.log2(bs[-1])
def YT(v): return Y1 - (Y1 - Y0) * (math.log10(max(v, 1)) / 4.3)
for b in bs: d.line([XB(b), Y0, XB(b), Y1], fill=GRID)
for e in range(0, 5): d.line([X0, YT(10 ** e), X1, YT(10 ** e)], fill=GRID)
for name, sh in zip(['MTIA v2', 'RNGD', 'H100 SXM', 'Trainium3', 'TPU7x (Ironwood)', 'MI355X'], [60, 95, 130, 165, 205, 245]):
    c = dc['chips'][name]
    d.line([(XB(b), YT(v)) for b, v in zip(bs, c['tps'])], fill=sh, width=3)
    dashed(d, (X0, YT(c['asymptote'])), (X1, YT(c['asymptote'])), sh // 2 + 20)
im.save(f'{OUT}/decode.png')

# Weight-stationary utilization versus rows streamed (M, log scale 1 to 10,000), K = N = 8,192,
# for 32 x 32 (brightest), 128 x 128 and 256 x 256 (dimmest) arrays.
wc = D['ws_curve']
im, d = new()
X0, X1, Y0, Y1 = 40, W - 20, 20, H - 30
def XM(m): return X0 + (X1 - X0) * math.log10(m) / 4
def YU(u): return Y1 - (Y1 - Y0) * u
for e in range(0, 5): d.line([XM(10 ** e), Y0, XM(10 ** e), Y1], fill=GRID)
for u in (0.25, 0.5, 0.75, 1.0): d.line([X0, YU(u), X1, YU(u)], fill=GRID)
for key, sh in (('S256', 90), ('S128', 160), ('S32', 245)):
    d.line([(XM(m), YU(u)) for m, u in zip(wc['M'], wc[key])], fill=sh, width=3)
im.save(f'{OUT}/wsutil.png')

# Systolic wavefront, three snapshots side by side of a 16 x 16 output-stationary array at cycles 8, 18
# and 32 of 46: brightness = number of MACs the PE has completed so far (0 to 16).
im, d = new()
n, cyc = 16, [8, 18, 32]; cell = 11; gap = 2; pw = n * (cell + gap)
ox = [(W - 3 * pw - 2 * 24) // 2 + i * (pw + 24) for i in range(3)]; oy = (H - pw) // 2
for p, t in enumerate(cyc):
    for r in range(n):
        for c in range(n):
            done = max(0, min(n, t - r - c + 1))
            v = 18 + int(227 * done / n)
            x, y = ox[p] + c * (cell + gap), oy + r * (cell + gap)
            d.rectangle([x, y, x + cell, y + cell], fill=v)
im.save(f'{OUT}/wave.png')

# TCO: share of five-year cost that is electricity (y, 0 to 50%) versus capital cost per kW of IT load
# (x, 10,000 to 50,000 USD), for electricity at 0.04 (dimmest), 0.08, 0.12 and 0.16 USD/kWh (brightest).
tc = D['tco']
im, d = new()
X0, X1, Y0, Y1 = 40, W - 20, 20, H - 30
def XC(c): return X0 + (X1 - X0) * (c - 10000) / 40000
def YS(s): return Y1 - (Y1 - Y0) * s / 0.5
for c in range(10000, 50001, 10000): d.line([XC(c), Y0, XC(c), Y1], fill=GRID)
for s in (0.1, 0.2, 0.3, 0.4, 0.5): d.line([X0, YS(s), X1, YS(s)], fill=GRID)
for p, sh in zip(tc['prices'], (80, 135, 190, 245)):
    e = 1.2 * 8760 * 5 * p
    d.line([(XC(c), YS(e / (e + c))) for c in range(10000, 50001, 500)], fill=sh, width=3)
im.save(f'{OUT}/tco.png')
print('figures written to', OUT)
