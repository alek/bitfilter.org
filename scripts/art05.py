# Draws the images for issue 05 as 8-bit greyscale PNGs: python3 scripts/art05.py issues/05/images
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

random.seed(1102)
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


# Cover: a weight matrix shown as tone, with a few columns edited
random.seed(4)
W = [[random.gauss(0, 1) for _ in range(72)] for _ in range(48)]
EDIT = {11, 12, 40, 57}
def weights(x, y):
    i, j = int(x // 10), int(y // 10)
    if x % 10 < 1 or y % 10 < 1: return .03
    w = W[j][i] * (.15 if i in EDIT else 1)
    v = .5 + .22 * w
    return 1 if i in EDIT and j % 6 == 0 else max(.04, min(.96, v))
save('weights', weights)

# Exp 1: a 10 by 10 grid game, and where first-layer weights concentrate
def grid(x, y):
    if x < 360:
        i, j = int((x - 30) // 30), int((y - 90) // 30)
        if not (0 <= i < 10 and 0 <= j < 10): return .03
        if (x - 30) % 30 < 2 or (y - 90) % 30 < 2: return .2
        if j == 9 and 3 <= i <= 5: return .95
        if j < 2: return .6
        if (i, j) == (6, 5): return 1
        return .06
    i, j = int((x - 390) // 30), int((y - 90) // 30)
    if not (0 <= i < 10 and 0 <= j < 10): return .03
    if (x - 390) % 30 < 2 or (y - 90) % 30 < 2: return .03
    return min(.95, .08 + (.85 if j == 9 else .12 * random.Random(i * 10 + j).random()))
save('grid', grid)

# Exp 4: a car on a ramp, a red strip, a wheel past it
def ramp(x, y):
    g = 400 - max(0, min(1, (x - 200) / 320)) * 200
    if y > g: return .25 if (x // 6 + y // 6) % 2 else .18
    if abs(y - g) < 3: return .9
    if 455 < x < 500 and abs(y - (400 - (x - 200) / 320 * 200) + 4) < 5: return .03 if int(x / 4) % 2 else .95
    cx, cy = 120, 400 - 40
    if abs(x - cx) < 60 and abs(y - cy) < 16: return .85
    for wx in (cx - 40, cx + 40):
        s = sphere(x, y, wx, cy + 22, 18)
        if s is not None: return .2 + .7 * s
    return .03
save('ramp', ramp)

# Exp 5: Breakout, where the ball will land
def breakout(x, y):
    if y < 110 and 30 < x < 690 and (y // 22) % 1 == 0 and x % 60 > 3 and y % 22 > 3 and y > 20: return .3 + .15 * ((y // 22) % 3)
    if abs(y - 440) < 8 and 410 < x < 500: return .95
    bx, by = 180, 200
    if math.hypot(x - bx, y - by) < 9: return 1
    path = [(bx, by), (40, 300), (455, 440 - 1)]
    if seg(x, y, path[0], path[1]) < 1.5 and int((x + y) / 7) % 2: return .6
    if seg(x, y, (40, 300), (455, 436)) < 1.5 and int((x + y) / 7) % 2: return .6
    if abs(x - 455) < 1.5 and 448 < y < 470: return .9
    if x < 20 or x > 700: return .2
    return .03
save('breakout', breakout)

# Exp 6: a 9 by 9 Go board
random.seed(66)
ST = {}
for _ in range(26): ST[(random.randrange(9), random.randrange(9))] = random.choice('bw')
def go9(x, y):
    s = 46; ox, oy = 240 - 4 * s, 240 - 4 * s
    i, j = round((x - ox) / s), round((y - oy) / s)
    if 0 <= i < 9 and 0 <= j < 9 and (i, j) in ST:
        st = sphere(x, y, ox + i * s, oy + j * s, 21)
        if st is not None: return .55 + .45 * st if ST[(i, j)] == 'w' else .03 + .2 * st
    if ox - 24 < x < ox + 8 * s + 24 and oy - 24 < y < oy + 8 * s + 24:
        if ox <= x <= ox + 8 * s and oy <= y <= oy + 8 * s and (abs((x - ox) % s) < 1.2 or abs((y - oy) % s) < 1.2): return .03
        return .5
    return .03
save('go9', go9, 480, 480)

# Exp 7: where head 10.2 looks, in each model (numbers from the article)
SY = [(85.7, 3.5), (0.75, 94.3)]
def attention(x, y):
    if abs(y - 420) < 1.5 and 40 < x < 440: return .6
    for k, (user, nums) in enumerate(SY):
        for m, v in enumerate((user, nums)):
            x0 = 70 + k * 200 + m * 80
            if x0 < x < x0 + 56 and 420 - 360 * v / 100 < y < 420: return .95 if m == 0 else .45
    return .03
save('attention', attention, 480, 480)

# Exp 8: a reasoning loop
def loop(x, y):
    dx, dy = x - 360, y - 240; r = math.hypot(dx, dy); a = math.atan2(dy, dx)
    for k in range(9):
        rr = 60 + k * 19 + 19 * (a + math.pi) / (2 * math.pi)
        if abs(r - rr) < 1.8 + (9 - k) * .25 and r < 240: return .95 - k * .07
    return .03
save('loop', loop)

# Exp 8: subtracting one direction from a column
def subtract(x, y):
    O = (200, 380); A = (520, 110); B = (520, 300)
    if arrow(x, y, O, A, 3.5, 22): return .95
    if arrow(x, y, O, B, 3.5, 22): return .6
    if seg(x, y, A, B) < 1.6 and int(y / 6) % 2: return .6
    if arrow(x, y, (600, 120), (600, 290), 2, 16): return .9
    return .03
save('subtract', subtract)

# Exp 8: Qwen3.5-0.8B by forward-pass budget (numbers from the article)
Q = [(0, 7.9, 93.0), (10, 12.3, 87.2), (25, 14.1, 86.4), (50, 48.1, 33.1)]
def qwen(x, y):
    if abs(y - 430) < 1.5 and x > 60 or abs(x - 60) < 1.5 and y < 430: return .6
    for k, (_, m, t) in enumerate(Q):
        x0 = 110 + k * 150
        if x0 < x < x0 + 50 and 430 - 3.8 * t < y < 430: return .4
        if x0 + 60 < x < x0 + 110 and 430 - 3.8 * m < y < 430: return .95
    return .03
save('qwen', qwen)

# The critique: three cups, one trick done three ways
def cups(x, y):
    if abs(y - 380) < 2 and 60 < x < 660: return .5
    for k, cx in enumerate((180, 360, 540)):
        t = (380 - y) / 200
        if 0 <= t <= 1 and abs(x - cx) < 80 - 30 * t: return .9 - .25 * abs(x - cx) / 80
        if k == 1 and math.hypot(x - cx, y - 395) < 13 and y > 382: return sphere(x, y, cx, 395, 13) or .5
    return .03
save('cups', cups)

def last(x, y):
    i, j = int(x // 10), int(y // 10)
    if x % 10 < 1 or y % 10 < 1: return .03
    return .9 if i == 40 and j == 24 else .07 + .06 * (abs(W[j][i]) > 1.5)
save('last', last)
print('done')
