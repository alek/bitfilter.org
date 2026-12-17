# Draws the images for issue 03 as 8-bit greyscale PNGs: python3 scripts/art03.py issues/03/images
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

random.seed(2027)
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

# Cover: a lens held over a field of activations
act = {(i, j): (random.random() ** 6) for i in range(90) for j in range(60)}
def lens(x, y):
    r = math.hypot(x - 430, y - 230)
    if abs(r - 150) < 5: return .95
    if r < 150:
        X, Y = 430 + (x - 430) / 3.2, 230 + (y - 230) / 3.2
        i, j = int(X // 8), int(Y // 8)
        fx, fy = (X % 8) / 8, (Y % 8) / 8
        if .1 < fx < .9 and .1 < fy < .9: return .12 + .85 * act[(i, j)]
        return .04
    if seg(x, y, (536, 336), (660, 460)) < 14: return .7
    i, j = int(x // 8), int(y // 8)
    return (.08 + .5 * act[(i, j)]) if (x % 8 > 1 and y % 8 > 1) else .03
save('lens', lens)

# A single unit: many weighted inputs, one output
random.seed(3)
IN = [(60, 40 + k * 26, random.uniform(-1, 1)) for k in range(16)]
def neuron(x, y):
    if math.hypot(x - 470, y - 240) < 46: return sphere(x, y, 470, 240, 46) or 0
    if seg(x, y, (516, 240), (690, 240)) < 4: return .95
    for sx, sy, w in IN:
        if math.hypot(x - sx, y - sy) < 7: return .8
        if seg(x, y, (sx, sy), (430, 240)) < .6 + 3.2 * abs(w): return .25 + .7 * (w > 0)
    return .03
save('neuron', neuron)

# Feature visualisation: a texture grown to excite one unit
def featvis(x, y):
    u, v = x / 720 * 9, y / 480 * 6
    w = fbm(u * .6, v * .6) * 6
    a = math.sin(u * 3.1 + w) * math.cos(v * 2.7 - w * .8)
    b = math.sin(math.hypot(u - 4.5, v - 3) * 4 - w)
    return max(0, min(1, .5 + .32 * a + .22 * b))
save('feature-vis', featvis)

# Curve detectors: eight units, each tuned to a curve at one orientation
def curves(x, y):
    i, j = int(x // 180), int(y // 240); cx, cy = i * 180 + 90, j * 240 + 120
    k = i + 4 * j; th = k * math.pi / 4
    dx, dy = x - cx, y - cy
    rx, ry = dx * math.cos(th) + dy * math.sin(th), -dx * math.sin(th) + dy * math.cos(th)
    r = math.hypot(rx, ry + 70); a = math.atan2(rx, ry + 70)
    if abs(r - 80) < 5 and abs(a) < .85: return .95
    if abs(dx) > 84 or abs(dy) > 114: return .03
    return .08 + .1 * max(0, 1 - abs(r - 80) / 60) * (abs(a) < .85)
save('curves', curves)

# Superposition: five features, two dimensions
P5 = [(360 + 190 * math.cos(-math.pi / 2 + k * 2 * math.pi / 5), 250 + 190 * math.sin(-math.pi / 2 + k * 2 * math.pi / 5)) for k in range(5)]
def pentagon(x, y):
    if abs(x - 360) < 1 and abs(y - 250) < 220 or abs(y - 250) < 1 and abs(x - 360) < 320: return .3
    for i, p in enumerate(P5):
        q = P5[(i + 1) % 5]
        if seg(x, y, p, q) < 1.2 and int((x + y) / 6) % 2: return .4
    for p in P5:
        if arrow(x, y, (360, 250), p, 3.5, 24): return .95
    return .03
save('pentagon', pentagon)

# W transpose W for five features in two dimensions
def gram(i, j):
    return .5 + .45 * math.cos((i - j) * 2 * math.pi / 5)
save('gram', cells(5, 5, gram, 480, 480, .1), 480, 480)

# A schematic phase diagram: how often a feature appears, how much it matters
def phase(x, y):
    if x < 60 or y > 420: return .03 if not (abs(x - 60) < 2 or abs(y - 420) < 2) else .8
    u, v = (x - 60) / 640, (420 - y) / 400
    b1 = .55 + .35 * (u - .5)
    b2 = .25 + .5 * u ** 2
    if v > b1: return .85
    if v > b2: return .45 if (x // 4 + y // 4) % 2 else .3
    return .1
save('phase', phase)

# How alike are random directions? Measured, in 3 and in 1000 dimensions
def histogram(dim, n=2500, bins=60):
    rnd = random.Random(dim)
    def unit():
        v = [rnd.gauss(0, 1) for _ in range(dim)]; s = math.sqrt(sum(a * a for a in v)); return [a / s for a in v]
    vs = [unit() for _ in range(80)]
    cs = [sum(a * b for a, b in zip(vs[i], vs[j])) for i in range(80) for j in range(i + 1, 80)]
    h = [0] * bins
    for c in cs: h[min(bins - 1, int((c + 1) / 2 * bins))] += 1
    m = max(h)
    def f(x, y):
        if y > 440: return .03 if abs(y - 442) > 1.5 else .7
        if abs(x - 240) < 1 and y > 40: return .35
        k = int(x / 480 * bins)
        top = 440 - 380 * h[k] / m
        return .9 if y > top and (x % 8) > 1 else .03
    return f
save('cos-3', histogram(3), 480, 480)
save('cos-1000', histogram(1000), 480, 480)

# Attention patterns: a previous token head and an induction head
N = 24
def attn(kind):
    def v(i, j):
        if i > j: return .04
        if kind == 'prev': return .95 if i == j - 1 else .1
        if j >= 12 and i == j - 11: return .95
        return .1 + .08 * (i == j)
    return v
save('attention-prev', cells(N, N, lambda i, j: attn('prev')(i, j), 480, 480, .12), 480, 480)
save('attention-induction', cells(N, N, lambda i, j: attn('ind')(i, j), 480, 480, .12), 480, 480)

# The residual stream, with blocks reading from it and writing to it
def residual(x, y):
    if abs(x - 360) < 18: return .55 + .4 * (y / 480)
    for k in range(5):
        cy = 50 + k * 92; side = -1 if k % 2 else 1
        bx = 360 + side * 170
        if abs(x - bx) < 70 and abs(y - cy) < 26: return .85 if (abs(x - bx) > 66 or abs(y - cy) > 22) else .2
        if seg(x, y, (360 + side * 18, cy + 30), (bx - side * 70, cy + 14)) < 2: return .7
        if seg(x, y, (bx - side * 70, cy - 14), (360 + side * 18, cy - 30)) < 2: return .7
    return .03
save('residual', residual)

# Activation patching, schematic: where in the network a fact is carried
def patching(i, j):
    hot = {(3, 4): .95, (3, 5): .8, (4, 5): .6, (9, 9): .9, (9, 10): .75, (10, 11): .7, (11, 11): .55}
    return hot.get((i, j), .08 + .05 * ((i * 7 + j * 3) % 5) / 4)
save('patching', cells(12, 12, lambda i, j: patching(i, j), 480, 480, .1), 480, 480)

# Modular addition as rotation: 113 points on a clock
M = 113
def clock(x, y):
    dx, dy = x - 360, y - 240; r = math.hypot(dx, dy)
    a = (math.atan2(dy, dx) + math.pi / 2) % (2 * math.pi)
    k = round(a / (2 * math.pi) * M) % M
    if abs(r - 200) < 7 and abs(a - k * 2 * math.pi / M) * 200 < 2.6: return .95 if k not in (38, 61, 99) else .03
    p = lambda n: (360 + 200 * math.sin(n * 2 * math.pi / M), 240 - 200 * math.cos(n * 2 * math.pi / M))
    if math.hypot(x - p(38)[0], y - p(38)[1]) < 12 or math.hypot(x - p(61)[0], y - p(61)[1]) < 12: return .95
    if math.hypot(x - p(99)[0], y - p(99)[1]) < 16: return 1 if math.hypot(x - p(99)[0], y - p(99)[1]) > 9 else .03
    if seg(x, y, (360, 240), p(38)) < 2 or seg(x, y, (360, 240), p(61)) < 2: return .5
    if seg(x, y, (360, 240), p(99)) < 3.5: return .9
    return .03
save('clock', clock)

# Grokking, schematic: training is solved early, the test set much later
def grok(x, y):
    if abs(y - 440) < 1.5 and x > 60 or abs(x - 60) < 1.5 and y < 440: return .6
    u = (x - 60) / 640
    train = 420 - 360 / (1 + math.exp(-(u - .12) * 40))
    test = 420 - 360 / (1 + math.exp(-(u - .68) * 30))
    if x > 60 and abs(y - train) < 3: return .95
    if x > 60 and abs(y - test) < 3 and (x // 10) % 2: return .95
    return .03
save('grokking', grok)

# Dense neurons against a sparse code
random.seed(11)
DENSE = [random.uniform(.15, .95) for _ in range(32)]
SPARSE = [0] * 96
for k in random.sample(range(96), 5): SPARSE[k] = random.uniform(.6, 1)
def bars(vals):
    n = len(vals)
    def f(x, y):
        k = int(x / 480 * n); fx = x / 480 * n - k
        if abs(y - 400) < 1: return .5
        h = vals[k] * 340
        return .9 if 400 - h < y < 400 and .15 < fx < .85 else .03
    return f
save('dense', bars(DENSE), 480, 480)
save('sparse', bars(SPARSE), 480, 480)

# Feature splitting: one feature becomes two, then four, then eight
def split(x, y):
    levels = [[(360, 50)]]
    for d in range(1, 4):
        n = 2 ** d; levels.append([(60 + (600 / (n - 1)) * k if n > 1 else 360, 50 + d * 125) for k in range(n)])
    for d in range(1, 4):
        for k, p in enumerate(levels[d]):
            if seg(x, y, levels[d - 1][k // 2], p) < 1.8: return .55
    for d, row in enumerate(levels):
        for p in row:
            r = 26 - d * 4
            if math.hypot(x - p[0], y - p[1]) < r: return sphere(x, y, p[0], p[1], r) or .2
    return .03
save('split', split)

# A suspension bridge in fog
def bridge(x, y):
    fog = .15 + .35 * fbm(x / 200, y / 120) * (y / 480)
    deck = 330
    for tx in (190, 530):
        if abs(x - tx) < 9 and 90 < y < 480: return .92
        if abs(x - tx) < 18 and (abs(y - 120) < 6 or abs(y - 210) < 6): return .92
    def cable(x):
        if x < 190: return 90 + (deck - 90) * ((190 - x) / 190) ** 1.6 * .9
        if x > 530: return 90 + (deck - 90) * ((x - 530) / 190) ** 1.6 * .9
        t = (x - 360) / 170; return deck - 20 - (deck - 110) * t * t
    c = cable(x)
    if abs(y - c) < 2.5: return .9
    if y > c and y < deck and x % 14 < 1.5: return .55
    if abs(y - deck) < 7: return .85
    if y > deck + 7: return .05 + .12 * fbm(x / 60, y / 30) * ((y - deck) / 150)
    return fog
save('bridge', bridge)

# Dark matter: what a dictionary explains, and the haze it leaves
random.seed(5)
BL = [(random.uniform(40, 680), random.uniform(40, 440), random.uniform(10, 40)) for _ in range(30)]
def dark(x, y):
    v = sum(math.exp(-((x - a) ** 2 + (y - b) ** 2) / (2 * s * s)) for a, b, s in BL)
    haze = .22 * fbm(x / 40, y / 40)
    return min(1, (.9 if v > .5 else 0) + haze)
save('dark-matter', dark)

# An attribution graph: tokens at the bottom, output at the top
NODES = {'a': (120, 420), 'b': (300, 420), 'c': (480, 420), 'd': (620, 420), 'e': (210, 300), 'f': (420, 300), 'g': (580, 300), 'h': (300, 180), 'i': (520, 180), 'o': (420, 60)}
EDGES = [('a', 'e', 1), ('b', 'e', .4), ('b', 'f', 1), ('c', 'f', .5), ('d', 'g', .6), ('c', 'g', .3), ('e', 'h', .5), ('f', 'h', 1), ('g', 'i', .4), ('f', 'i', .3), ('h', 'i', 1), ('h', 'o', .4), ('i', 'o', 1)]
def graph(x, y):
    for k, (px, py) in NODES.items():
        if abs(x - px) < 34 and abs(y - py) < 18: return .95 if (abs(x - px) > 31 or abs(y - py) > 15) else (.55 if k in 'bfhio' else .15)
    for a, b, w in EDGES:
        (x1, y1), (x2, y2) = NODES[a], NODES[b]
        if seg(x, y, (x1, y1 - 18), (x2, y2 + 18)) < .8 + 3 * w: return .4 + .5 * w
    return .03
save('graph', graph)

# Word vectors: man to woman, king to queen
def vectors(x, y):
    A, B, C, D = (150, 380), (330, 250), (430, 360), (610, 230)
    if arrow(x, y, A, B, 3, 22) or arrow(x, y, C, D, 3, 22): return .95
    if seg(x, y, A, C) < 1.5 and int(x / 6) % 2 or seg(x, y, B, D) < 1.5 and int(x / 6) % 2: return .5
    for p in (A, B, C, D):
        if math.hypot(x - p[0], y - p[1]) < 9: return .95
    return .03
save('vectors', vectors)

# A linear probe: two clouds and the plane between them
random.seed(9)
C1 = [(random.gauss(250, 70), random.gauss(300, 60)) for _ in range(70)]
C2 = [(random.gauss(470, 70), random.gauss(180, 60)) for _ in range(70)]
def probe(x, y):
    if abs((x - 360) * .48 - (y - 240) * .88) < 2: return .7
    for px, py in C1:
        if math.hypot(x - px, y - py) < 6: return .95
    for px, py in C2:
        d = math.hypot(x - px, y - py)
        if 3.5 < d < 6.5: return .95
    return .03
save('probe', probe)

# Othello: a board in the middle of a game
BOARD = ['........', '...o....', '..oox...', '..xxx...', '..xoxo..', '...o....', '........', '........']
def othello(x, y):
    if not (120 < x < 600 and 0 < y < 480): return .03
    i, j = int((x - 120) // 60), int(y // 60); fx, fy = (x - 120) % 60, y % 60
    if fx < 2 or fy < 2: return .03
    c = BOARD[j][i]
    if c == '.': return .3
    s = sphere(x, y, 120 + i * 60 + 31, j * 60 + 31, 24)
    if s is None: return .3
    return .55 + .45 * s if c == 'o' else .03 + .15 * s
save('othello', othello)

# Ablation: a small network with one unit removed
LAY = [[(120, 90 + k * 100) for k in range(4)], [(360, 60 + k * 90) for k in range(5)], [(600, 140 + k * 100) for k in range(3)]]
GONE = (360, 240)
def ablate(x, y):
    for L in LAY:
        for p in L:
            d = math.hypot(x - p[0], y - p[1])
            if p == GONE:
                if d < 22 and (abs((x - p[0]) - (y - p[1])) < 4 or abs((x - p[0]) + (y - p[1])) < 4): return .95
                if abs(d - 22) < 2: return .4
            elif d < 22: return sphere(x, y, p[0], p[1], 22) or .2
    for a, b in ((0, 1), (1, 2)):
        for p in LAY[a]:
            for q in LAY[b]:
                if seg(x, y, p, q) < 1.2: return .12 if GONE in (p, q) else .5
    return .03
save('ablate', ablate)

# The last page: a field of units, all dark but one
def last(x, y):
    if math.hypot(x - 470, y - 300) < 6: return 1
    return .14 if (x % 24 in (11, 12) and y % 24 in (11, 12)) else .03
save('last', last)
print('done')
