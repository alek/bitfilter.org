# Draws the images for article 08 as 8-bit greyscale PNGs: python3 scripts/art08.py issues/08/images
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

random.seed(1910)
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


import json, os, cmath
def disc_img(circles, W=720, H=480, fill=.9, edge=None, bg=.03, frame=None):
    # circles: list of (cx, cy, r, tone)
    grid = {}
    cell = 24
    for k, (cx, cy, r, t) in enumerate(circles):
        for gx in range(int((cx - r) // cell), int((cx + r) // cell) + 1):
            for gy in range(int((cy - r) // cell), int((cy + r) // cell) + 1):
                grid.setdefault((gx, gy), []).append(k)
    def f(x, y):
        if frame and (abs(x - frame[0]) < 1.5 or abs(x - frame[2]) < 1.5 or abs(y - frame[1]) < 1.5 or abs(y - frame[3]) < 1.5) and frame[0] - 2 <= x <= frame[2] + 2 and frame[1] - 2 <= y <= frame[3] + 2: return .6
        for k in grid.get((int(x // cell), int(y // cell)), ()):
            cx, cy, r, t = circles[k]
            d = math.hypot(x - cx, y - cy)
            if d < r:
                if edge and d > r - edge: return .95
                return t
        return bg
    return f

# Hexagonal packing of the plane, and the square one
def lattice(hexa, R=26, W=480, H=480):
    cs = []
    for j in range(-2, 16):
        for i in range(-2, 16):
            if hexa: cx, cy = i * 2 * R + (R if j % 2 else 0), j * R * math.sqrt(3)
            else: cx, cy = i * 2 * R, j * 2 * R
            cs.append((cx, cy, R - 1, .8))
    return disc_img(cs, W, H)
save('hexagonal', lattice(True), 480, 480)
save('square-lattice', lattice(False), 480, 480)
cover = []
for j in range(-2, 22):
    for i in range(-2, 32):
        cx, cy = i * 26 + (13 if j % 2 else 0), j * 13 * math.sqrt(3)
        d = math.hypot(cx - 470, cy - 250)
        cover.append((cx, cy, 12.4, .85 if d < 190 else .35))
save('cover', disc_img(cover))

# Small proved packings of equal circles in a square: n = 2, 4, 5, 9
def sq(n):
    if n == 2: pts = [(0, 0), (1, 1)]
    elif n == 4: pts = [(0, 0), (1, 0), (0, 1), (1, 1)]
    elif n == 5: pts = [(0, 0), (1, 0), (0, 1), (1, 1), (.5, .5)]
    else: pts = [(i / 2, j / 2) for i in range(3) for j in range(3)]
    dmin = min(math.dist(a, b) for a in pts for b in pts if a != b)
    r = dmin / 2 / (1 + dmin)  # unit square holding circles of radius r: centres in [r, 1-r]
    return [(r + (1 - 2 * r) * x, r + (1 - 2 * r) * y, r) for x, y in pts]
small = []
for k, n in enumerate((2, 4, 5, 9)):
    ox = 30 + k * 170
    for cx, cy, r in sq(n): small.append((ox + cx * 150, 165 + cy * 150, r * 150 - 1.2, .85))
save('small-squares', disc_img(small, frame=None) if False else (lambda f: (lambda x, y: .6 if any(abs(x - (30 + k * 170)) < 1.2 or abs(x - (180 + k * 170)) < 1.2 for k in range(4)) and 165 <= y <= 315 or any((30 + k * 170) <= x <= (180 + k * 170) for k in range(4)) and (abs(y - 165) < 1.2 or abs(y - 315) < 1.2) else f(x, y)))(disc_img(small)))

# Seven equal circles in a circle
c7 = [(360, 240, 70, .85)] + [(360 + 140 * math.cos(k * math.pi / 3), 240 + 140 * math.sin(k * math.pi / 3), 70, .85) for k in range(6)]
c7f = disc_img([(a, b, r - 1.5, t) for a, b, r, t in c7])
save('seven', lambda x, y: .6 if abs(math.hypot(x - 360, y - 240) - 210) < 1.5 else c7f(x, y))

# Our own run: 26 circles in a unit square, maximising the sum of radii (data from scripts/sumradii26.json)
D = json.load(open(os.path.join(os.path.dirname(__file__), 'sumradii26.json')))
S = 440; ox, oy = 140, 20
cs = [(ox + x * S, oy + y * S, r * S - .8, .3 + .65 * r / max(c[2] for c in D['circles'])) for x, y, r in D['circles']]
f26 = disc_img(cs)
save('sum26', lambda x, y: .6 if (ox - 2 <= x <= ox + S + 2 and oy - 2 <= y <= oy + S + 2) and (abs(x - ox) < 1.5 or abs(x - ox - S) < 1.5 or abs(y - oy) < 1.5 or abs(y - oy - S) < 1.5) else f26(x, y))

# An Apollonian gasket from Descartes' theorem, root quadruple (-1, 2, 2, 3)
def gasket(limit=3000):
    k0, k1, k2, k3 = -1, 2, 2, 3
    z0 = 0; z1 = 0.5; z2 = -0.5
    # third inner circle of curvature 3 tangent to all: centre on imaginary axis
    z3 = complex(0, 2 / 3)
    out = [(k0, z0), (k1, z1), (k2, z2), (k3, z3), (3, complex(0, -2 / 3))]
    stack = [((k0, z0), (k1, z1), (k2, z2), (k3, z3)), ((k0, z0), (k1, z1), (k2, z2), (3, complex(0, -2 / 3)))]
    seen = set()
    while stack:
        a, b, c, d = stack.pop()
        k = 2 * (a[0] + b[0] + c[0]) - d[0]
        if k > limit: continue
        z = (2 * (a[0] * a[1] + b[0] * b[1] + c[0] * c[1]) - d[0] * d[1]) / k
        key = (k, round(z.real, 6), round(z.imag, 6))
        if key in seen: continue
        seen.add(key); out.append((k, z))
        n = (k, z)
        stack += [(a, b, n, c), (a, c, n, b), (b, c, n, a)]
    return out
G = gasket(1200)
cs = []
for k, z in G:
    if k <= 0: continue
    r = 228 / k
    cs.append((360 + z.real * 228, 240 + z.imag * 228, r, .06))
gf = disc_img(cs, edge=1.6)
save('apollonian', lambda x, y: (.95 if abs(math.hypot(x - 360, y - 240) - 228) < 1.5 else gf(x, y)))
print('gasket circles', len(G))

# Circles carried through a conformal map (w = z squared), in the spirit of Rodin and Sullivan
cs = []
R0 = .045
for j in range(0, 30):
    for i in range(0, 30):
        x0, y0 = .08 + i * 2 * R0 + (R0 if j % 2 else 0), .08 + j * R0 * math.sqrt(3)
        if x0 > 1.2 or y0 > 1.2 or math.hypot(x0, y0) > 1.15: continue
        z = complex(x0, y0); w = z * z; dw = abs(2 * z)
        cs.append((360 + w.real * 230, 455 - w.imag * 300, R0 * dw * 265 * .92, .8))
save('conformal', disc_img(cs))

# A Fourier certificate, schematic: f is negative past distance 1, and its transform is never negative
def cert(x, y):
    if abs(y - 240) < 1 and x > 40: return .5
    if abs(x - 60) < 1 and 40 < y < 440: return .5
    r = (x - 60) / 600 * 3.2
    if r < 0: return .03
    fv = (1 - r * r) * math.exp(-1.1 * r * r) * (1 + .6 * math.cos(2.4 * r)) / 1.6
    if abs(y - (240 - 190 * fv)) < 3: return .95
    if abs(x - (60 + 600 / 3.2)) < 1.2 and int(y / 6) % 2: return .6
    return .03
save('certificate', cert)

def last(x, y):
    d = math.hypot(x - 360, y - 240)
    return .9 if d < 6 else (.25 if abs(d - 40) < 1 else .03)
save('last', last)
print('done')
