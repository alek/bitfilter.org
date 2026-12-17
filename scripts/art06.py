# Draws the images for issue 06 as 8-bit greyscale PNGs: python3 scripts/art06.py issues/06/images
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

random.seed(606)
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


def axes(x, y):
    return (abs(y - 430) < 1.5 and x > 60) or (abs(x - 60) < 1.5 and y < 430)
def bars(groups, scale=100, width=40, gap=14, group_gap=60, x0=90):
    # groups: list of lists of (value, tone)
    def f(x, y):
        if axes(x, y): return .6
        cx = x0
        for g in groups:
            for v, tone in g:
                if cx < x < cx + width and 430 - 380 * v / scale < y < 430: return tone
                cx += width + gap
            cx += group_gap
        return .03
    return f

# Tower of Hanoi, mid-solution
def hanoi(x, y):
    if abs(y - 420) < 6 and 40 < x < 680: return .5
    for px in (140, 360, 580):
        if abs(x - px) < 4 and 160 < y < 420: return .5
    pegs = {140: [7, 6, 5, 2], 360: [4, 3], 580: [1]}
    for px, discs in pegs.items():
        for k, d in enumerate(discs):
            yy = 410 - k * 26
            if abs(y - yy) < 11 and abs(x - px) < 18 + d * 13: return .95 - .06 * (d % 3)
    return .03
save('hanoi', hanoi)

# The cliff: accuracy against problem size, schematic
def cliff(x, y):
    if axes(x, y): return .6
    u = (x - 60) / 640
    if u <= 0: return .03
    a = 420 - 360 / (1 + math.exp((u - .45) * 22))
    b = 420 - 360 / (1 + math.exp((u - .62) * 22))
    if abs(y - a) < 3 and (x // 10) % 2: return .6
    if abs(y - b) < 3: return .95
    return .03
save('cliff', cliff)

# LRM-Modulo: o1-preview alone, then with a sound verifier (numbers from Valmeekam et al. 2024)
save('modulo', bars([[(23.6, .4), (98.2, .95)], [(12.7, .4), (43.6, .95)], [(64, .4), (94, .95)], [(10, .4), (65, .95)]], width=46, gap=8, group_gap=56, x0=96))

# PlanBench, zero-shot (numbers from Valmeekam, Stechly and Kambhampati 2024)
save('planbench', bars([[(35.5, .3), (62.6, .55), (97.8, .95)], [(0, .3), (0.8, .55), (52.8, .95)]], width=56, gap=12, group_gap=110, x0=110))

# TravelPlanner and its successors (numbers from the papers; different settings)
save('travel', bars([[(0.6, .3)], [(10, .4)], [(21.2, .55)], [(56.9, .75)], [(93.9, .95)]], width=70, gap=0, group_gap=50, x0=100))

# Constant depth against a long chain
def depth(x, y):
    if x < 330:
        for k in range(3):
            yy = 120 + k * 120
            for j in range(6):
                if math.hypot(x - (50 + j * 52), y - yy) < 12: return .9
                if k < 2:
                    for j2 in range(6):
                        if seg(x, y, (50 + j * 52, yy + 12), (50 + j2 * 52, yy + 108)) < .8: return .3
        return .03
    for k in range(10):
        cx, cy = 400 + (k % 5) * 66, 120 + (k // 5) * 240 + (0 if (k // 5) % 2 == 0 else 0)
        if math.hypot(x - cx, y - cy) < 12: return .9
        nx = 400 + ((k + 1) % 5) * 66; ny = 120 + ((k + 1) // 5) * 240
        if k < 9 and (k + 1) % 5 and seg(x, y, (cx + 12, cy), (nx - 12, ny)) < 1.6: return .6
    if seg(x, y, (664, 132), (400, 348)) < 1.6 and int(x / 6) % 2: return .6
    return .03
save('depth', depth)

# Generate and check
def loop(x, y):
    for cx, tone in ((200, .9), (520, .5)):
        if abs(x - cx) < 90 and abs(y - 240) < 50: return .95 if (abs(x - cx) > 86 or abs(y - 240) > 46) else tone * .3
    if arrow(x, y, (290, 215), (430, 215), 2, 16): return .9
    if arrow(x, y, (430, 265), (290, 265), 2, 16): return .5
    if arrow(x, y, (610, 240), (690, 240), 2, 16): return .95
    return .03
save('loop', loop)

# Blocksworld
def blocks(x, y):
    if abs(y - 420) < 3 and 40 < x < 680: return .6
    stacks = [(140, 3), (330, 1), (520, 4)]
    for sx, n in stacks:
        for k in range(n):
            if abs(x - sx) < 44 and 420 - (k + 1) * 80 + 4 < y < 420 - k * 80 - 2:
                edge = abs(x - sx) > 40 or y < 420 - (k + 1) * 80 + 8 or y > 420 - k * 80 - 6
                return .95 if edge else .2 + .15 * ((k + sx // 100) % 3)
    return .03
save('blocks', blocks)

# Evolving programs: a population, its lineage, the best one lit
random.seed(41)
GEN = [[(80 + g * 112, 60 + random.uniform(0, 360), random.random()) for _ in range(7)] for g in range(6)]
PAR = [[random.randrange(7) for _ in range(7)] for _ in range(6)]
def evolve(x, y):
    for g in range(6):
        for i, (px, py, fit) in enumerate(GEN[g]):
            if math.hypot(x - px, y - py) < 6 + 6 * fit: return 1 if (g == 5 and i == 2) else .3 + .5 * fit
            if g and seg(x, y, GEN[g - 1][PAR[g][i]][:2], (px, py)) < .9: return .35
    return .03
save('evolve', evolve)

def last(x, y):
    if math.hypot(x - 360, y - 240) < 5: return 1
    return .03
save('last', last)
print('done')
