# Draws the images for article 10 as 8-bit greyscale PNGs: python3 scripts/art10.py issues/10/images
import math, random, struct, sys, zlib

OUT = sys.argv[1]
def save(name, f, W=720, H=480):
    rows = bytearray()
    for y in range(H):
        rows.append(0)
        for x in range(W):
            v = f(x, y)
            rows.append(0 if v < .07 else max(0, min(255, int(255 * v))))
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(f'{OUT}/{name}.png', 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(bytes(rows), 9)) + chunk(b'IEND', b''))

random.seed(1958)
G = [[random.random() for _ in range(64)] for _ in range(64)]
def noise(x, y):
    xi, yi = math.floor(x), math.floor(y); u, v = x - xi, y - yi
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    g = lambda a, b: G[b % 64][a % 64]
    return (g(xi, yi) * (1 - u) + g(xi + 1, yi) * u) * (1 - v) + (g(xi, yi + 1) * (1 - u) + g(xi + 1, yi + 1) * u) * v
def fbm(x, y, o=5): return sum(noise(x * 2 ** i, y * 2 ** i) / 2 ** (i + 1) for i in range(o))
def sphere(x, y, cx, cy, r, light=(-.6, -.55, .58)):
    u, v = (x - cx) / r, (y - cy) / r; d = u * u + v * v
    if d >= 1: return None
    return max(0, light[0] * u + light[1] * v + light[2] * math.sqrt(1 - d))
def seg(x, y, a, b):
    (x1, y1), (x2, y2) = a, b; dx, dy = x2 - x1, y2 - y1
    L = dx * dx + dy * dy or 1
    t = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / L))
    return math.hypot(x - x1 - t * dx, y - y1 - t * dy)
def inside(x, y, poly):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def arrow(x, y, a, b, w=3, head=20):
    if seg(x, y, a, b) < w: return True
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; ux, uy = dx / L, dy / L
    return inside(x, y, [b, (b[0] - head * ux + head * .5 * uy, b[1] - head * uy - head * .5 * ux), (b[0] - head * ux - head * .5 * uy, b[1] - head * uy + head * .5 * ux)])
def cells(cols, rows, val, W=720, H=480, pad=.18, bg=.03):
    cw, ch = W / cols, H / rows
    def f(x, y):
        i, j = int(x // cw), int(y // ch); fx, fy = x / cw - i, y / ch - j
        if fx < pad / 2 or fx > 1 - pad / 2 or fy < pad / 2 or fy > 1 - pad / 2: return bg
        return val(i, j)
    return f


import json, os
def axes(x, y, x0=60, y0=430): return (abs(y - y0) < 1.5 and x > x0) or (abs(x - x0) < 1.5 and y < y0)
R = json.load(open(os.path.join(os.path.dirname(__file__), 'co2run.json')))

# Cover: many series stacked, like a wall of sensors
random.seed(3)
SER = [(random.uniform(.02, .12), random.uniform(0, 6), random.uniform(.2, 1), random.uniform(-.3, .3)) for _ in range(24)]
def cover(x, y):
    k = int(y // 20); yy = y % 20
    if k >= 24: return .03
    f, ph, a, tr = SER[k]
    v = 10 + 6 * a * math.sin(x * f + ph) + tr * x / 60 + 2 * (noise(x / 9, k * 3.1) - .5)
    return .9 if abs(yy - (20 - v)) < 1.1 else .03
save('cover', cover)

# The CO2 forecast: history, truth, and three forecasts (from scripts/co2run.json)
ctx, test = R['context'][-60:], R['test']; H = len(test); N = len(ctx)
ALL = ctx + test
lo_, hi_ = min(ALL) - 1, max(ALL) + 1
m2 = R['models']['amazon/chronos-2']; nd = R['models']['Seasonal naive with yearly drift']
def X(i): return 60 + i / (N + H - 1) * 640
def Y(v): return 430 - (v - lo_) / (hi_ - lo_) * 380
def co2(x, y):
    if axes(x, y): return .6
    i = (x - 60) / 640 * (N + H - 1)
    if i < 0: return .03
    k = int(i); t = i - k
    def at(seq, j): return seq[min(j, len(seq) - 1)]
    if abs(x - X(N - .5)) < 1 and int(y / 6) % 2: return .4
    if k < N - 1:
        v = at(ctx, k) * (1 - t) + at(ctx, k + 1) * t
        return .7 if abs(y - Y(v)) < 3 else .03
    j = k - N
    if j >= 0 and j < H - 1:
        lo = m2['lo'][j] * (1 - t) + m2['lo'][j + 1] * t; hi = m2['hi'][j] * (1 - t) + m2['hi'][j + 1] * t
        tv = test[j] * (1 - t) + test[j + 1] * t
        med = m2['median'][j] * (1 - t) + m2['median'][j + 1] * t
        dr = nd['median'][j] * (1 - t) + nd['median'][j + 1] * t
        if abs(y - Y(tv)) < 3.4: return .95
        if abs(y - Y(med)) < 2.8 and (x // 7) % 2: return .8
        if abs(y - Y(dr)) < 2.4 and (x // 4) % 3 == 0: return .6
        if Y(hi) < y < Y(lo): return .16
    return .03
save('co2', co2)

# Chronos-style tokens: scale a series, then cut its range into bins (computed)
def tokens(x, y):
    if axes(x, y): return .6
    u = (x - 60) / 640
    if u < 0: return .03
    v = .5 + .3 * math.sin(u * 14) + .12 * math.sin(u * 47) + .1 * (noise(u * 30, 1) - .5)
    bins = 24
    b = min(bins - 1, max(0, int(v * bins)))
    cy = 430 - (b + .5) / bins * 380
    if abs((y - 50) % (380 / bins)) < .8 and y > 50: return .12
    if abs(y - cy) < 380 / bins / 2 - 1 and int(u * 120) % 1 == 0 and int((x - 60) / (640 / 120)) % 2 == 0: return .55
    if abs(y - (430 - v * 380)) < 1.6: return .95
    return .03
save('tokens', tokens)

# Patches: a series cut into windows, each window one token
def patches(x, y):
    u = (x - 40) / 640
    if u < 0 or u > 1: return .03
    v = 240 - 90 * math.sin(u * 11) - 40 * math.sin(u * 37) - 30 * (noise(u * 25, 2) - .5)
    if abs(y - v) < 2: return .95
    k = int(u * 16)
    px = 40 + k * 40
    if abs(x - px) < 1 and 110 < y < 370: return .4
    if 390 < y < 420 and abs(x - (px + 20)) < 16: return .6 if k % 2 else .35
    if 110 < y < 370 and k % 2: return .08
    return .03
save('patches', patches)

# Synthetic series in the style of KernelSynth: random sums and products of simple kernels (computed)
import numpy as np
rng = np.random.default_rng(7)
def gp_sample(kind, n=160):
    t = np.linspace(0, 1, n)[:, None]
    d = t - t.T
    K = np.zeros((n, n))
    for k in kind:
        if k == 'rbf': K += np.exp(-d ** 2 / (2 * .08 ** 2))
        if k == 'per': K += np.exp(-2 * np.sin(np.pi * np.abs(d) / .12) ** 2 / .5 ** 2)
        if k == 'lin': K += .6 * (t @ t.T)
        if k == 'noise': K += .004 * np.eye(n)
    L = np.linalg.cholesky(K + 1e-4 * np.eye(n))
    s = L @ rng.standard_normal(n)
    return (s - s.min()) / (s.max() - s.min() + 1e-9)
KS = [gp_sample(k) for k in (['rbf'], ['per', 'noise'], ['per', 'lin'], ['rbf', 'per'], ['lin', 'noise'], ['per', 'rbf', 'noise'])]
def synth(x, y):
    i, j = int(x // 240), int(y // 240)
    k = j * 3 + i
    if k >= 6: return .03
    fx, fy = (x % 240) - 20, (y % 240)
    if fx < 0 or fx >= 200: return .03
    s = KS[k]; idx = fx / 200 * (len(s) - 1); a = int(idx); t = idx - a
    b = min(a + 1, len(s) - 1)
    y1, y2 = 200 - s[a] * 160, 200 - s[b] * 160
    if min(y1, y2) - 1.6 <= fy <= max(y1, y2) + 1.6 and abs(fy - (y1 * (1 - t) + y2 * t)) < max(1.8, abs(y2 - y1) / 2 + 1): return .95
    return .12 if abs(fy - 210) < .8 else .03
save('synth', synth)

# Many variables at once: a grid where each row is a variate attended across time and across rows
def grid(x, y):
    # Every cell outlined; the target's own row and column filled at half tone; the target solid.
    r, c = int((y - 60) // 50), int((x - 60) // 50)
    if not (0 <= r < 7 and 0 <= c < 12): return .03
    fx, fy = (x - 60) % 50, (y - 60) % 50
    if fx < 4 or fy < 4: return .03
    if r == 3 and c == 8: return 1.0
    if fx < 7 or fy < 7 or fx > 46 or fy > 46: return .85
    if r == 3 or c == 8: return .5
    return .03
save('grid', grid)

# GIFT-Eval CRPS, lower is better (recomputed from the leaderboard results files, late October 2026)
LB = [('EXAONE-Forecast-Agent', .419, 'a'), ('STRIDE with Synapse', .423, 'a'), ('PDM-Nano', .433, 'z'), ('TimeH2O-v1', .441, 'z'), ('Timestral-209M', .446, 'z'),
      ('TimesFM-3', .456, 'z'), ('TiRex-2', .467, 'z'), ('Toto-2.0 2.5B', .476, 'z'), ('Timer-S1', .485, 'z'), ('Chronos-2', .485, 'z'), ('TiRex', .488, 'z'),
      ('TimesFM-2.5', .490, 'z'), ('Moirai 2.0 small', .516, 'z'), ('Toto-1.0', .517, 'z'), ('TempoPFN', .533, 'z'), ('TabPFN-TS', .544, 'z'), ('Sundial base', .559, 'z')]
def board(x, y):
    if axes(x, y): return .6
    for k, (_, v, kind) in enumerate(LB):
        x0 = 78 + k * 37
        if x0 < x < x0 + 26 and 430 - 380 * (v - .35) / .25 < y < 430: return .95 if kind == 'a' else .5
    return .03
save('board', board)
print('done')
