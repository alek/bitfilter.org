# Draws the images for article 09 as 8-bit greyscale PNGs: python3 scripts/art09.py issues/09/images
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

random.seed(1965)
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
def bars(vals, top, x0=90, w=56, gap=22):
    def f(x, y):
        if axes(x, y): return .6
        for k, (v, tone) in enumerate(vals):
            a = x0 + k * (w + gap)
            if a < x < a + w and 430 - 380 * v / top < y < 430: return tone
        return .03
    return f

# Cover: a weight matrix whose rows spell bits
random.seed(5)
def cover(x, y):
    i, j = int(x // 12), int(y // 12)
    if x % 12 < 2 or y % 12 < 2: return .03
    v = noise(i * .31, j * .31)
    return .9 if (i * 7 + j * 13) % 11 == 0 else .1 + .5 * v
save('cover', cover)

# Cover (1965): the fraction of random labellings of P points a perceptron with N weights can realise (computed exactly)
def frac(P, N):
    if P <= N: return 1.0
    return 2 * sum(math.comb(P - 1, k) for k in range(N)) / 2 ** P
CURVES = {N: [frac(max(1, round(a * N)), N) for a in [i / 100 for i in range(1, 401)]] for N in (5, 25, 200)}
def capacity(x, y):
    if axes(x, y): return .6
    a = (x - 60) / 640 * 4
    if a <= .01: return .03
    if abs(x - (60 + 640 / 4 * 2)) < 1.2 and int(y / 6) % 2: return .45
    i = min(399, max(0, int(a * 100) - 1))
    for k, N in enumerate((5, 25, 200)):
        Y = 430 - 380 * CURVES[N][i]
        if abs(y - Y) < 2.6: return (.45, .7, .95)[k]
    return .03
save('capacity', capacity)

# Bits per parameter, from the papers
save('bits', bars([(16, .25), (8, .3), (3.83, .7), (3.6, .95), (2, .95), (1.58, .5), (0.7, .7)], 16, x0=90, w=58, gap=28))

# Compression: Chinchilla 70B against PNG and FLAC (Deletang et al. 2023)
save('compression', bars([(58.5, .35), (43.4, .95), (30.3, .35), (16.4, .95)], 70, x0=110, w=90, gap=50))

# Square-root space: t against sqrt(t log t), computed
def sqrtspace(x, y):
    if axes(x, y): return .6
    t = (x - 60) / 640 * 1000
    if t <= 1: return .03
    if abs(y - (430 - 380 * t / 1000)) < 2.6: return .5
    s = math.sqrt(t * math.log2(t))
    if abs(y - (430 - 380 * s / 1000)) < 3: return .95
    return .03
save('sqrtspace', sqrtspace)

# A compiled program: tokens through layers, with the heads that move information
def compiled(x, y):
    T = 8; L = 4
    for l in range(L + 1):
        for t in range(T):
            cx, cy = 90 + t * 78, 420 - l * 95
            if math.hypot(x - cx, y - cy) < 9: return .95 if l in (0, L) else .6
            if l < L:
                if seg(x, y, (cx, cy - 9), (cx, cy - 86)) < 1: return .25
                src = t - (1 if l == 0 else (2 if l == 1 else 0))
                if l in (0, 1) and src >= 0 and seg(x, y, (90 + src * 78, cy - 9), (cx, cy - 86)) < 1.6: return .85
    return .03
save('compiled', compiled)

# A model zoo: trained networks as points in weight space, coloured by how well they work
random.seed(8)
Z = [(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(260)]
def zoo(x, y):
    for a, b in Z:
        px, py = 360 + a * 120 + .4 * b * 60, 240 + b * 80
        if math.hypot(x - px, y - py) < 5:
            acc = 1 / (1 + math.exp(-(a * 1.6 - b * .5)))
            return .25 + .7 * acc
    return .03
save('zoo', zoo)

# Retrieval: weights against a database (RETRO: 25 times fewer parameters)
def retro(x, y):
    if 80 < x < 300 and 120 < y < 360: return .9 if (x - 80) % 10 < 7 and (y - 120) % 10 < 7 else .03
    if 440 < x < 484 and 296 < y < 340: return .9 if (x - 440) % 10 < 7 and (y - 296) % 10 < 7 else .03
    if 540 < x < 680 and 80 < y < 400: return .35 if int(y) % 12 < 2 else (.15 if int(x) % 18 < 1 else .03)
    if arrow(x, y, (535, 240), (492, 300), 1.6, 12): return .7
    return .03
save('retro', retro)

# Memorise, then generalise: a schematic of the Morris et al. picture
def phases(x, y):
    if axes(x, y): return .6
    u = (x - 60) / 640
    if u <= 0: return .03
    cap = 380 * .7
    mem = min(u / .45, 1) * cap if u < .55 else cap * (1 - (u - .55) * 1.3)
    gen = 380 * max(0, (u - .45) * 1.4)
    if abs(y - (430 - mem)) < 3: return .95
    if abs(y - (430 - min(380, gen))) < 3 and (x // 9) % 2: return .6
    if abs(y - (430 - cap)) < 1 and (x // 5) % 2: return .35
    return .03
save('phases', phases)

def last(x, y):
    i, j = int(x // 12), int(y // 12)
    if x % 12 < 2 or y % 12 < 2: return .03
    return .9 if (i, j) == (30, 20) else .07
save('last', last)
print('done')
