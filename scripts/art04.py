# Draws the images for issue 04 as 8-bit greyscale PNGs: python3 scripts/art04.py issues/04/images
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

random.seed(1971)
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
DATA = json.load(open(os.path.join(os.path.dirname(__file__), 'sat04.json')))

# Cover: a four dimensional cube of assignments, a few of them satisfying
V = [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)]
def proj(v):
    a, b, c, d = [2 * t - 1 for t in v]
    s = 1 + .38 * d
    return (360 + (a * 120 + c * 55) * s, 240 + (b * 120 - c * 35) * s)
PV = {v: proj(v) for v in V}
E = [(u, w) for u in V for w in V if sum(x != y for x, y in zip(u, w)) == 1 and u < w]
LIT = {(1, 0, 1, 1), (0, 1, 1, 0), (1, 1, 0, 1)}
def cube(x, y):
    for v in V:
        p = PV[v]; d = math.hypot(x - p[0], y - p[1])
        if v in LIT and d < 16: return sphere(x, y, p[0], p[1], 16) or .2
        if d < 8: return .45
    for u, w in E:
        if seg(x, y, PV[u], PV[w]) < 1.6: return .6
    return .03
save('cube', cube)

# Growth: n, n squared and 2 to the n, on the same axes
def growth(x, y):
    if abs(y - 440) < 1.5 and x > 60 or abs(x - 60) < 1.5 and y < 440: return .6
    n = (x - 60) / 640 * 30
    if n <= 0: return .03
    for f, dash in ((lambda n: n, 0), (lambda n: n * n, 1), (lambda n: 2 ** n, 2)):
        Y = 440 - f(n) / 900 * 400
        if abs(y - Y) < 3 and (dash == 0 or (x // (6 * dash + 4)) % 2): return .95
    return .03
save('growth', growth)

# One in a million: 1,024 cells, one of them the answer
def needle(i, j): return 1 if (i, j) == (21, 9) else .22
save('needle', cells(32, 32, needle, 480, 480, .25), 480, 480)

# A search tree over assignments, with dead branches pruned
random.seed(60)
DEAD = set()
def tree(x, y):
    for d in range(6):
        n = 2 ** d; y0 = 30 + d * 72; y1 = y0 + 72
        for k in range(n):
            x0 = 40 + (k + .5) * 640 / n
            for c in (0, 1):
                x1 = 40 + (2 * k + c + .5) * 640 / (2 * n)
                if seg(x, y, (x0, y0), (x1, y1)) < 1.6:
                    return .9 if (d + 1, 2 * k + c) not in DEAD else .22
    return .03
for d in range(1, 7):
    for k in range(2 ** d):
        if (d - 1, k // 2) in DEAD or (d >= 2 and random.random() < .3): DEAD.add((d, k))
save('tree', tree)

# Measured: random 3-SAT on 50 variables, by clauses per variable
def plot(key):
    xs = [r for r, _, _ in DATA]; lo, hi = xs[0], xs[-1]
    top = max(row[key] for row in DATA)
    def val(r):
        for (r0, *a), (r1, *b) in zip(DATA, DATA[1:]):
            if r0 <= r <= r1:
                t = (r - r0) / (r1 - r0); return (a[key - 1] * (1 - t) + b[key - 1] * t) / top
        return 0
    def f(x, y):
        if abs(y - 440) < 1.5 and x > 60 or abs(x - 60) < 1.5 and y < 440: return .6
        if x > 60 and abs(y - 440) < 8 and abs((x - 60) % 80) < 1.5: return .6
        if x <= 60: return .03
        r = lo + (x - 60) / 640 * (hi - lo)
        Y = 440 - 380 * val(r)
        if abs(y - Y) < 3: return .95
        if y > Y and (x // 3 + y // 3) % 4 == 0: return .35
        return .03
    return f
save('sat-phase', plot(1))
save('sat-cost', plot(2))

# A formula as a graph: variables above, clauses below
random.seed(3)
VX = [(60 + k * 75, 110) for k in range(9)]
CL = [(110 + k * 100, 370, random.sample(range(9), 3), [random.choice((1, -1)) for _ in range(3)]) for k in range(6)]
def factor(x, y):
    for p in VX:
        if math.hypot(x - p[0], y - p[1]) < 18: return sphere(x, y, p[0], p[1], 18) or .2
    for cx, cy, vs, sg in CL:
        if abs(x - cx) < 18 and abs(y - cy) < 18: return .9
        for v, s in zip(vs, sg):
            if seg(x, y, VX[v], (cx, cy)) < 1.8: return .9 if s > 0 else (.9 if int((x + y) / 8) % 2 else .03)
    return .03
save('factor', factor)

# Graph colouring: twelve nodes, three colours, no edge joining two of the same
random.seed(8)
GN = [(360 + 190 * math.cos(k * .5236) * (1 if k % 2 else .62), 240 + 190 * math.sin(k * .5236) * (1 if k % 2 else .62)) for k in range(12)]
GE = [(k, (k + 1) % 12) for k in range(12)] + [(k, (k + 3) % 12) for k in range(0, 12, 2)] + [(1, 7), (4, 10)]
COL = [k % 3 for k in range(12)]
def colouring(x, y):
    for k, p in enumerate(GN):
        if math.hypot(x - p[0], y - p[1]) < 22: return (.95, .55, .25)[COL[k]] if math.hypot(x - p[0], y - p[1]) < 19 else .03
    for a, b in GE:
        if seg(x, y, GN[a], GN[b]) < 1.6: return .6
    return .03
save('colouring', colouring)

# A tour through cities
random.seed(21)
CT = [(random.uniform(60, 660), random.uniform(50, 430)) for _ in range(28)]
tour = [CT.pop(0)]
while CT:
    q = min(CT, key=lambda c: math.hypot(c[0] - tour[-1][0], c[1] - tour[-1][1])); CT.remove(q); tour.append(q)
def tsp(x, y):
    for p in tour:
        if math.hypot(x - p[0], y - p[1]) < 7: return 1
    for a, b in zip(tour, tour[1:] + tour[:1]):
        if seg(x, y, a, b) < 1.6: return .6
    return .03
save('tour', tsp)

# Reductions: SAT at the root, other problems reached from it
RN = {'s': (360, 60), 'a': (180, 180), 'b': (540, 180), 'c': (90, 310), 'd': (270, 310), 'e': (450, 310), 'f': (630, 310), 'g': (180, 430), 'h': (540, 430)}
RE = [('s', 'a'), ('s', 'b'), ('a', 'c'), ('a', 'd'), ('b', 'e'), ('b', 'f'), ('d', 'g'), ('e', 'h')]
def reductions(x, y):
    for k, p in RN.items():
        if abs(x - p[0]) < 46 and abs(y - p[1]) < 20: return .95 if k == 's' else (.85 if abs(x - p[0]) > 43 or abs(y - p[1]) > 17 else .2)
    for a, b in RE:
        if arrow(x, y, (RN[a][0], RN[a][1] + 20), (RN[b][0], RN[b][1] - 22), 1.8, 14): return .7
    return .03
save('reductions', reductions)

# The classes, nested
RINGS = [(110, 70, 'P'), (170, 110, 'NP'), (230, 150, 'PSPACE'), (290, 185, 'EXPTIME'), (345, 220, 'EXPSPACE')]
def classes(x, y):
    for k, (rx, ry, _) in enumerate(RINGS):
        cx = 360 - (len(RINGS) - 1 - k) * 0
        r = math.hypot((x - 360 - k * 4) / rx, (y - 240 - k * 3) / ry)
        if abs(r - 1) * min(rx, ry) < 2: return .95
    r0 = math.hypot((x - 360) / 110, (y - 240) / 70)
    if r0 < 1: return .55
    return .03 + .05 * (sum(math.hypot((x - 360 - k * 4) / a, (y - 240 - k * 3) / b) < 1 for k, (a, b, _) in enumerate(RINGS)))
save('classes', classes)

# A Go board, partway through a game
random.seed(19)
STONES = {}
for _ in range(70):
    i, j = random.randrange(19), random.randrange(19); STONES[(i, j)] = random.choice('bw')
def go(x, y):
    s = 24; ox, oy = 360 - 9 * s, 240 - 9 * s
    i, j = round((x - ox) / s), round((y - oy) / s)
    if 0 <= i < 19 and 0 <= j < 19 and (i, j) in STONES:
        st = sphere(x, y, ox + i * s, oy + j * s, 11)
        if st is not None: return .55 + .45 * st if STONES[(i, j)] == 'w' else .03 + .2 * st
    if ox - 14 < x < ox + 18 * s + 14 and oy - 14 < y < oy + 18 * s + 14:
        if ox <= x <= ox + 18 * s and oy <= y <= oy + 18 * s and (abs((x - ox) % s) < 1 or abs((y - oy) % s) < 1): return .03
        return .5
    return .03
save('go', go)

# A spot check: a long proof, a few random places read
random.seed(92)
BITS = [random.random() < .5 for _ in range(96)]
CHECK = random.sample(range(96), 3)
def spot(x, y):
    k = int((x - 24) // 7)
    if 0 <= k < 96 and 220 < y < 260 and (x - 24) % 7 < 5: return .95 if BITS[k] else .3
    for c in CHECK:
        cx = 24 + c * 7 + 2.5
        if arrow(x, y, (cx, 110), (cx, 205), 1.5, 14): return .95
        if abs(x - cx) < 8 and abs(y - 240) < 28 and not (abs(x - cx) < 5 and abs(y - 240) < 25): return .95
    return .03
save('spot-check', spot)

# A circuit of gates
GATES = [(140, 120), (140, 240), (140, 360), (330, 180), (330, 320), (520, 250)]
WIRES = [((40, 90), 0), ((40, 150), 0), ((40, 210), 1), ((40, 270), 1), ((40, 330), 2), ((40, 390), 2), (GATES[0], 3), (GATES[1], 3), (GATES[1], 4), (GATES[2], 4), (GATES[3], 5), (GATES[4], 5)]
def circuit(x, y):
    for gx, gy in GATES:
        r = math.hypot((x - gx) / 40, (y - gy) / 30)
        if r < 1 and x > gx - 40: return .95 if r > .85 or x < gx - 34 else .2
    if seg(x, y, (560, 250), (690, 250)) < 2: return .95
    for a, g in WIRES:
        b = (GATES[g][0] - 38, GATES[g][1]); a2 = (a[0] + 40, a[1]) if a in GATES else a
        mid = (b[0] - 30, a2[1])
        if seg(x, y, a2, mid) < 1.6 or seg(x, y, mid, (mid[0], b[1])) < 1.6 or seg(x, y, (mid[0], b[1]), b) < 1.6: return .6
    for a, _ in WIRES[:6]:
        if math.hypot(x - a[0], y - a[1]) < 6: return .9
    return .03
save('circuit', circuit)

# Three walls: relativisation, natural proofs, algebrisation
def walls(x, y):
    for k, wx in enumerate((220, 380, 540)):
        if abs(x - wx) < 22 and y > 80 + k * 30:
            row = int((y - 80) // 18); off = 11 if row % 2 else 0
            if (y - 80) % 18 < 2 or (x - wx + 22 + off) % 22 < 2: return .12
            return .7 - k * .12
    if y > 440: return .2
    return .03
save('walls', walls)

# The end: an unlit cube, one corner on
def last(x, y):
    for v in V:
        p = PV[v]
        if v == (1, 1, 1, 1) and math.hypot(x - p[0], y - p[1]) < 7: return 1
    for u, w in E:
        if seg(x, y, PV[u], PV[w]) < 1: return .18
    return .03
save('last', last)
print('done')
