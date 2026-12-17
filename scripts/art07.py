# Draws the images for issue 07 as 8-bit greyscale PNGs: python3 scripts/art07.py issues/07/images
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

random.seed(1025)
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


def axes(x, y): return (abs(y - 430) < 1.5 and x > 60) or (abs(x - 60) < 1.5 and y < 430)

# Groups joined by a few shared measurements
random.seed(3)
GR = [(150, 150), (360, 110), (570, 150), (250, 340), (470, 340)]
PTS = [(gx + random.gauss(0, 34), gy + random.gauss(0, 28), g) for g, (gx, gy) in enumerate(GR) for _ in range(14)]
def groups(x, y):
    for gx, gy in GR:
        if abs(math.hypot((x - gx) / 92, (y - gy) / 72) - 1) < .02: return .45
    for i, (px, py, g) in enumerate(PTS):
        if math.hypot(x - px, y - py) < 6: return .95
    for a, b in ((0, 1), (1, 2), (0, 3), (3, 4), (4, 2), (1, 4)):
        if seg(x, y, GR[a], GR[b]) < 1.5 and int((x + y) / 7) % 2: return .6
    return .03
save('groups', groups)

# Before and after fixing the measurements: tangled clauses, then separate blocks
random.seed(9)
V = [(60 + (i % 10) * 40, 60 + (i // 10) * 40) for i in range(100)]
E = [(random.randrange(100), random.randrange(100)) for _ in range(140)]
def tangle(x, y):
    for p in V:
        if math.hypot(x - p[0], y - p[1]) < 5: return .95
    for a, b in E:
        if seg(x, y, V[a], V[b]) < .8: return .35
    return .03
save('tangle', tangle, 480, 480)
def blocks(x, y):
    for p in V:
        if math.hypot(x - p[0], y - p[1]) < 5: return .95
    for a, b in E:
        if (V[a][0] - 60) // 200 == (V[b][0] - 60) // 200 and (V[a][1] - 60) // 200 == (V[b][1] - 60) // 200:
            if seg(x, y, V[a], V[b]) < .8: return .5
    for cx in (40, 240, 440):
        if abs(x - 240) < 210 and abs(abs(y - 240) - 0) < 0: pass
    if (abs(x - 250) < 1.5 or abs(y - 250) < 1.5) and 40 < x < 440 and 40 < y < 440 and int((x + y) / 6) % 2: return .6
    return .03
save('blocks', blocks, 480, 480)

# Hermite interpolation: a curve known only near t = 1..Q, read off at 0
def H(t): return 1.1 + .5 * math.sin(1.3 * t) - .12 * t + .02 * t * t
def interp(x, y):
    if axes(x, y): return .6
    t = (x - 60) / 640 * 8.5
    if t < 0: return .03
    Y = 430 - 120 * H(t)
    near = any(abs(t - k) < .35 for k in range(1, 8))
    if abs(y - Y) < 3: return .95 if near else (.35 if int(x / 5) % 2 else .03)
    for k in range(1, 8):
        if math.hypot(x - (60 + k * 640 / 8.5), y - (430 - 120 * H(k))) < 7: return 1
    if math.hypot(x - 60, y - (430 - 120 * H(0))) < 11 and math.hypot(x - 60, y - (430 - 120 * H(0))) > 6: return 1
    return .03
save('interp', interp)

# The swap on [r] x [r]: symmetric pairs fixed, antisymmetric pairs flipped
def swap(x, y):
    r = 8; s = 52; ox, oy = 240 - r * s / 2, 240 - r * s / 2
    i, j = int((x - ox) // s), int((y - oy) // s)
    if not (0 <= i < r and 0 <= j < r): return .03
    fx, fy = (x - ox) % s, (y - oy) % s
    if fx < 3 or fy < 3: return .03
    if i == j: return .95
    return .6 if i < j else .25
save('swap', swap, 480, 480)

# Binomial distribution with an interpolation window (computed)
Qn, pp, Rw = 60, .4375, 16
PM = [math.comb(Qn, k) * pp ** k * (1 - pp) ** (Qn - k) for k in range(Qn + 1)]
A0 = round(Qn * pp - (Rw - 1) / 2)
def binom(x, y):
    if axes(x, y): return .6
    k = int((x - 60) / 640 * (Qn + 1))
    if not 0 <= k <= Qn: return .03
    top = 430 - 380 * PM[k] / max(PM)
    inwin = A0 <= k < A0 + Rw
    if top < y < 430 and (x - 60) % (640 / (Qn + 1)) > 2: return .95 if inwin else .35
    return .03
save('binomial', binom)

# Tovey's cycle: copies of one variable forced equal
def cycle(x, y):
    n = 7
    P = [(240 + 160 * math.cos(-math.pi / 2 + k * 2 * math.pi / n), 240 + 160 * math.sin(-math.pi / 2 + k * 2 * math.pi / n)) for k in range(n)]
    for p in P:
        s = sphere(x, y, p[0], p[1], 22)
        if s is not None: return .3 + .65 * s
    for k in range(n):
        a, b = P[k], P[(k + 1) % n]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        a2 = (a[0] + dx / L * 28, a[1] + dy / L * 28); b2 = (b[0] - dx / L * 28, b[1] - dy / L * 28)
        if arrow(x, y, a2, b2, 2, 14): return .8
    return .03
save('cycle', cycle, 480, 480)

# An expander: bipartite double cover of a small Cayley graph
NL = 12
def expander(x, y):
    L = [(80 + k * 51, 90) for k in range(NL)]; R = [(80 + k * 51, 390) for k in range(NL)]
    for p in L + R:
        if math.hypot(x - p[0], y - p[1]) < 8: return .95
    for k in range(NL):
        for sft in (1, 3, 7):
            if seg(x, y, L[k], R[(k + sft) % NL]) < .9: return .45
    return .03
save('expander', expander)

# How fast is subexponential? The exponent as a fraction of n, ignoring constants (computed)
def ratio(x, y):
    if axes(x, y): return .6
    lg = 1 + (x - 60) / 640 * 99  # log10 n from 1 to 100
    if x <= 60: return .03
    ln = lg * math.log(10)
    a = 1 / math.sqrt(ln)
    b = min(1.2, math.log(ln) ** 2 / math.sqrt(ln)) if ln > math.e else 1.2
    if abs(y - (430 - 380 * a)) < 3: return .95
    if abs(y - 50) < 1.5 and (x // 8) % 2: return .6
    return .03
save('ratio', ratio)

# A tensor network: clause nodes, variable trees, wires
random.seed(12)
CN = [(100 + k * 105, 120) for k in range(6)]
VN = [(70 + k * 82, 360) for k in range(8)]
WI = [(c, v) for c in range(6) for v in random.sample(range(8), 3)]
def tensor(x, y):
    for p in CN:
        if abs(x - p[0]) < 18 and abs(y - p[1]) < 18: return .95 if (abs(x - p[0]) > 15 or abs(y - p[1]) > 15) else .3
    for p in VN:
        if math.hypot(x - p[0], y - p[1]) < 12: return .95
    for c, v in WI:
        if seg(x, y, (CN[c][0], CN[c][1] + 18), (VN[v][0], VN[v][1] - 12)) < 1.3: return .6
    return .03
save('tensor', tensor)

def last(x, y):
    if abs(y - 240) < 2 and 60 < x < 660: return .4
    if math.hypot(x - 260, y - 240) < 9: return 1
    return .03
save('last', last)
print('done')
