# Draws the plates for issue 02 as 8-bit greyscale PNGs: python3 scripts/art02.py issues/02/images
import math, random, struct, sys, zlib

OUT = sys.argv[1]
def save(name, f, W=720, H=480):
    rows = bytearray()
    for y in range(H):
        rows.append(0)
        for x in range(W):
            v = f(x, y)
            rows.append(0 if v < .07 else max(0, min(255, int(255 * v))))  # near black is black, so dithers stay clean
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(f'{OUT}/{name}.png', 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(bytes(rows), 9)) + chunk(b'IEND', b''))

random.seed(1921)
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
def line_dist(x, y, a, b):
    (x1, y1), (x2, y2) = a, b; dx, dy = x2 - x1, y2 - y1
    t = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x - x1 - t * dx, y - y1 - t * dy)
def inside(x, y, poly):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c

# 1: the world as a field of facts, some the case and some not
cells = {(i, j): random.random() for i in range(30) for j in range(20)}
save('facts', lambda x, y: (0.92 if cells[(x // 24, y // 24)] > .62 else 0.06) if 3 < x % 24 < 21 and 3 < y % 24 < 21 else 0.0)
# 1.13: logical space as a field of points
pts = [(random.uniform(0, 720), random.uniform(0, 480), random.uniform(2, 26)) for _ in range(90)]
save('logical-space', lambda x, y: min(1, sum(math.exp(-((x - px) ** 2 + (y - py) ** 2) / (2 * s * s)) for px, py, s in pts) * .9))
# 2.0131: a place for an argument
save('place', lambda x, y: 1 if math.hypot(x - 420, y - 220) < 14 else .85 if abs(math.hypot(x - 420, y - 220) - 34) < 2 else .7 if ((x % 40 in (19, 20, 21) and abs(y % 40 - 20) < 7) or (y % 40 in (19, 20, 21) and abs(x % 40 - 20) < 7)) else .04)
# 2.0251: space, time and colour
def floor_grid(x, y, horizon=150):
    if y <= horizon: return .05 + .2 * (1 - y / horizon)
    z = 4000 / (y - horizon); X = (x - 240) * z / 400
    return .85 if (abs(X % 40) < 1.6 * z / 30 + .6 or abs(z % 40) < 2.2) else .12
save('form-space', floor_grid, 480, 480)
save('form-time', lambda x, y: max([.9 if abs(y - (240 + 150 * math.sin(x / 38 + k * .7) * math.exp(-x / 520) * (1 - k / 8))) < 2.2 else 0 for k in range(8)] + [.05]), 480, 480)
save('form-colour', lambda x, y: .1 + .85 * (1 - min(1, math.hypot(x - 240, y - 240) / 330)) ** 1.4, 480, 480)
# 2.1: a picture of a picture of a picture
def droste(x, y):
    cx, cy, w, h, k = 360, 240, 680, 440, 0
    while k < 9:
        if abs(x - cx) > w / 2 or abs(y - cy) > h / 2: return .15 if k % 2 else .8
        if abs(abs(x - cx) - w / 2) < 3 or abs(abs(y - cy) - h / 2) < 3: return 1
        w, h, k = w * .7, h * .7, k + 1
        cx, cy = cx + w * .1, cy - h * .05
    s = sphere(x, y, cx, cy, h * .9); return s if s is not None else .5
save('droste', droste)
# 2.17: a body and its projection
def projection(x, y):
    s = sphere(x, y, 230, 190, 110)
    if s is not None: return s
    if ((x - 470) / 150) ** 2 + ((y - 400) / 38) ** 2 < 1: return .03
    for a in [(165, 95), (330, 270), (140, 260)]:
        if line_dist(x, y, (100, 30), (a[0] + (a[0] - 100) * 1.6, a[1] + (a[1] - 30) * 1.6)) < 1.2 and y > a[1]: return .6
    return .25 + .5 * (y / 480) if y > 300 else .2
save('projection', projection)
# 2.19: a map of contours
save('map', lambda x, y: 1 if (fbm(x / 260, y / 260) * 14) % 1 < .09 else .1 + fbm(x / 260, y / 260) * .3)
# 3.1431: signs made of tables, chairs and books
def box(x, y, ox, oy, w, d, h):
    a = (ox, oy); b = (ox + w, oy + w * .5); c = (ox + w - d, oy + w * .5 + d * .5); e = (ox - d, oy + d * .5)
    top = [ (p[0], p[1] - h) for p in (a, b, c, e)]
    if inside(x, y, top): return .95
    if inside(x, y, [e, c, (c[0], c[1] - h), (e[0], e[1] - h)]): return .55
    if inside(x, y, [c, b, (b[0], b[1] - h), (c[0], c[1] - h)]): return .25
    return None
def boxes(x, y):
    for spec in [(470, 250, 160, 120, 60), (250, 230, 120, 90, 140), (330, 360, 90, 70, 40)][::-1]:
        v = box(x, y, *spec)
        if v is not None: return v
    return .08 + .1 * y / 480
save('objects', boxes)
# 3.42: logical scaffolding
def scaffold(x, y):
    f = 1 - abs(x - 360) / 420
    for k, (dx, dy) in enumerate([(1, 0), (.866, .5), (.866, -.5)]):
        v = (x * dy - y * dx) % 46
        if v < 2.2 or v > 43.8: return .2 + .75 * f
    return .03
save('scaffold', scaffold)
# 4.014: the grooves of a gramophone record
def record(x, y):
    r = math.hypot(x - 360, y - 240); a = math.atan2(y - 240, x - 360)
    if r < 5: return 0
    if r < 72: return .85 if r > 66 else .7
    if r < 225: return .1 + .25 * (.5 + .5 * math.sin(r * 1.7)) + .45 * max(0, math.cos(2 * a - .6)) ** 6
    return .9 if r < 228 else .04
save('record', record)
# 4.463: tautology, a contingent proposition, contradiction
frame = lambda x, y: x < 10 or y < 10 or x > 469 or y > 469
save('tautology', lambda x, y: 1 if frame(x, y) else .97, 480, 480)
save('contingent', lambda x, y: 1 if frame(x, y) else (.97 if fbm(x / 160 + 3, y / 160) > .48 else .03), 480, 480)
save('contradiction', lambda x, y: 1 if frame(x, y) else .02, 480, 480)
# 5.5: successive negation
save('negation', lambda x, y: (.92 if int(math.hypot(x - 360, y - 240) / 22) % 2 else .06) * (1 if math.hypot(x - 360, y - 240) < 236 else .15))
# 5.5423: the cube, seen two ways
F = [(170, 170), (390, 170), (390, 390), (170, 390)]; B = [(p[0] + 130, p[1] - 110) for p in F]
EDGES = [(F[i], F[(i + 1) % 4]) for i in range(4)] + [(B[i], B[(i + 1) % 4]) for i in range(4)] + [(F[i], B[i]) for i in range(4)]
def cube(face):
    def f(x, y):
        if any(line_dist(x, y, a, b) < 3 for a, b in EDGES): return 1
        return .45 if inside(x, y, face) else .05
    return f
save('cube-front', cube(F), 720, 480)
save('cube-back', cube(B), 720, 480)
# 5.621, 5.632, 5.633, 5.64: world, limit, eye and point
save('one', lambda x, y: (lambda s: s if s is not None else .04)(sphere(x, y, 360, 240, 200)))
save('limit', lambda x, y: (lambda r: .95 if abs(r - 200) < 3 else .5 * fbm(x / 120, y / 120) if r < 200 else .02)(math.hypot(x - 360, y - 240)))
def eye(x, y):
    dx, dy = x - 40, y - 240
    if math.hypot(dx, dy) < 8: return 1
    a = abs(math.atan2(dy, dx))
    return max(.03, (1 - a / .9) * (1 - math.hypot(dx, dy) / 900)) if a < .9 else .03
save('eye', eye)
save('point', lambda x, y: (lambda r: 1 if r < 3 else .5 * math.exp(-r / 30) + (.12 if abs(r % 60 - 30) < 1 and r < 300 else 0) + .02)(math.hypot(x - 300, y - 260)))
# 6.341: a white surface with irregular black spots, described by three meshes
spots = lambda x, y: fbm(x / 110 + 9, y / 110 + 4) > .55
save('spots', lambda x, y: .03 if spots(x, y) else .95, 480, 480)
def mesh(cell_of, key='square'):
    memo = {}
    def f(x, y):
        c, edge = cell_of(x, y)
        if c not in memo:
            cx, cy = cell_centre(key, c); memo[c] = sum(spots(cx + dx, cy + dy) for dx in (-6, 0, 6) for dy in (-6, 0, 6)) > 4
        if edge: return .5
        return .03 if memo[c] else .95
    return f
S = 32
def cell_centre(key, c):
    if key == 'square': return c[0] * S + S / 2, c[1] * S + S / 2
    if key == 'tri':
        i, j, up = c; return i * S / 2 + S / 2, j * S * .866 + (S * .866) * (2 / 3 if up else 1 / 3)
    q, r = c; return S * .866 * (q + r / 2) * 1.0, S * .75 * r
def sq(x, y): return (x // S, y // S), x % S < 1.5 or y % S < 1.5
def tri(x, y):
    h = S * .866; j = int(y // h); fy = (y % h) / h
    u = x / (S / 2) - (0 if j % 2 == 0 else 1)
    i = math.floor(u); fu = u - i
    up = (fu > fy) if (i % 2 == 0) else (fu < 1 - fy)
    edge = fy < .05 or min(abs(fu - fy), abs(fu - (1 - fy))) < .05
    return (i, j, up), edge
def hexa(x, y):
    q = (x * .577 - y / 3) / (S / 2); r = (2 * y / 3) / (S / 2)
    xx, zz = q, r; yy = -xx - zz
    rx, ry, rz = round(xx), round(yy), round(zz)
    ddx, ddy, ddz = abs(rx - xx), abs(ry - yy), abs(rz - zz)
    if ddx > ddy and ddx > ddz: rx = -ry - rz
    elif ddy > ddz: ry = -rx - rz
    else: rz = -rx - ry
    edge = max(ddx, ddy, ddz) > .46
    return (rx, rz), edge
save('mesh-square', mesh(sq, 'square'), 480, 480)
save('mesh-triangle', mesh(tri, 'tri'), 480, 480)
def hex_centre(c):
    q, r = c; return (S / 2) * (1.732 * q + .866 * r), (S / 2) * 1.5 * r
cell_centre_orig = cell_centre
def cell_centre(key, c):
    return hex_centre(c) if key == 'hex' else cell_centre_orig(key, c)
save('mesh-hexagon', mesh(hexa, 'hex'), 480, 480)
# 6.4311: a visual field without limit
save('horizon', lambda x, y: floor_grid(x * .667, y, 200) if y > 200 else .05 + .5 * (y / 200) ** 3)
# 6.431: the world does not change but ceases
def end(x, y):
    for i in range(5):
        ridge = 480 * (.3 + i * .14) + 40 * math.sin(x / (140 - i * 15) + i * 1.9) + 30 * fbm(x / 200, i * 2.3)
        if y < ridge: v = (.9 - i * .15) if i else .7; break
    else: v = .1
    return v * max(0, 1 - x / 680) ** 1.6
save('end', end)
# 6.44: that it is
save('that', lambda x, y: (lambda r, a: min(1, (1 if r < 40 else 0) + (.8 * max(0, math.cos(a * 18)) ** 8 + .2) * math.exp(-r / 240)))(math.hypot(x - 360, y - 240), math.atan2(y - 240, x - 360)))
# 6.45: the world as a limited whole
def whole(x, y):
    s = sphere(x, y, 360, 240, 210)
    if s is None: return .03
    u, v = (x - 360) / 210, (y - 240) / 210; z = math.sqrt(max(0, 1 - u * u - v * v))
    lon = math.atan2(u, z); lat = math.asin(max(-1, min(1, v)))
    if abs((lon * 6 / math.pi) % 1 - .5) > .47 or abs((lat * 6 / math.pi) % 1 - .5) > .47: return min(1, s + .45)
    return s * .75
save('whole', whole)
# 6.54: the ladder, thrown away
def ladder(x, y):
    t = y / 480; spread = 60 + 140 * t; cx = 360 + 40 * (1 - t)
    fade = .25 + .75 * t ** 1.3
    if abs(x - (cx - spread)) < 2 + 6 * t or abs(x - (cx + spread)) < 2 + 6 * t: return .9 * fade + .03
    if abs(x - cx) < spread and (y + 30 * (1 - t)) % (24 + 60 * t) < 3 + 7 * t: return .9 * fade + .03
    return .03
save('ladder', ladder)
# 7: silence
random.seed(7)
quiet = {(random.randrange(720), random.randrange(480)) for _ in range(140)}
save('silence', lambda x, y: .9 if (x, y) in quiet else .02)

# ---- second set of plates ----
random.seed(2013)
# 2.013: a space of possible atomic facts, empty and with a thing in it
def possible(thing):
    def f(x, y):
        if thing and (lambda s: s is not None)(sphere(x, y, 456, 216, 70)): return sphere(x, y, 456, 216, 70)
        if x % 48 in (0, 1) or y % 48 in (0, 1): return .45
        return .04
    return f
save('space-empty', possible(False), 720, 480)
save('space-thing', possible(True), 720, 480)
# 2.03: objects hang one in another like the links of a chain
def chain(x, y):
    v = .03
    for i in range(-1, 8):
        cx = 60 + i * 100
        if i % 2 == 0:
            r = math.hypot((x - cx) / 72, (y - 240) / 42); w = .15
            if abs(r - 1) < w: v = max(v, .95 * (1 - .6 * abs(r - 1) / w))
        else:
            d = line_dist(x, y, (cx - 52, 240), (cx + 52, 240))
            if d < 10: v = max(v, .65 * (1 - .5 * d / 10))
    return v
save('chain', chain)
# 2.1512: a scale applied to reality, touching it only at its outermost points
def scale(x, y):
    if 300 < y < 360:
        if y < 304 or y > 356: return .9
        if x % 24 < 2 and y < 300 + (34 if x % 120 < 2 else 18): return .9
        return .18
    blob = math.hypot((x - 380) / 220, (y - 200) / 90) + .25 * (fbm(x / 90, y / 90) - .5)
    if blob < 1: return .55 + .4 * (1 - blob)
    if abs(x - 158) < 1.5 and 160 < y < 300 or abs(x - 604) < 1.5 and 160 < y < 300: return .8
    return .04
save('scale', scale)
# 3.144: names resemble points, propositions resemble arrows
P3 = [(random.uniform(60, 660), random.uniform(60, 420)) for _ in range(14)]
save('names', lambda x, y: 1 if any(math.hypot(x - a, y - b) < 9 for a, b in P3) else .04)
A3 = [((a, b), (a + 90 * math.cos(t), b + 90 * math.sin(t))) for (a, b), t in zip(P3, [random.uniform(0, 6.28) for _ in P3])]
def arrows(x, y):
    for a, b in A3:
        if line_dist(x, y, a, b) < 3: return 1
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        tip = [b, (b[0] - 22 * ux + 11 * uy, b[1] - 22 * uy - 11 * ux), (b[0] - 22 * ux - 11 * uy, b[1] - 22 * uy + 11 * ux)]
        if inside(x, y, tip): return 1
    return .04
save('arrows', arrows)
# 4.063: a black spot on white paper, and one point indicated
def spot(x, y):
    if abs(math.hypot(x - 520, y - 170) - 16) < 2.5 or (abs(x - 520) < 2 and abs(y - 170) < 30) or (abs(y - 170) < 2 and abs(x - 520) < 30): return .5
    r = math.hypot((x - 330) / 170, (y - 260) / 130) + .35 * (fbm(x / 140 + 2, y / 140) - .5)
    return .03 if r < 1 else .95
save('spot', spot)
# 4.123: this blue colour and that, brighter and darker
save('brighter', lambda x, y: .78 if 40 < x < 440 and 40 < y < 440 else .04, 480, 480)
save('darker', lambda x, y: .36 if 40 < x < 440 and 40 < y < 440 else .04, 480, 480)
# 5.143: contradiction vanishes outside, tautology inside all propositions
C5 = [(360 + 120 * math.cos(k * 2.094 + .5), 240 + 110 * math.sin(k * 2.094 + .5)) for k in range(3)] + [(360 + 150 * math.cos(k * 2.094 + 1.55), 240 + 135 * math.sin(k * 2.094 + 1.55)) for k in range(3)]
def venn(x, y):
    n = sum(math.hypot(x - a, y - b) < 160 for a, b in C5)
    edge = any(abs(math.hypot(x - a, y - b) - 160) < 1.6 for a, b in C5)
    if edge: return .85
    return .03 if n == 0 else .08 + n * .12 if n < 6 else 1
save('venn', venn)
# 5.511: an infinitely fine network, the great mirror
def mirror(x, y):
    dy = abs(y - 240)
    if dy < 1.5: return 1
    xb = (x - 360) * 240 / dy
    k = round(480 / dy - 1)
    on = abs((xb + 30) % 60 - 30) * dy / 240 < 1.2 or (k >= 1 and abs(dy - 480 / (k + 1)) < 1.2)
    v = (.9 if on else .05) if dy > 6 else .5
    return v if y > 240 else v * .7
save('mirror', mirror)
# 5.634: everything we see could also be otherwise
def field(seed):
    rnd = random.Random(seed); c = {(i, j): rnd.random() for i in range(20) for j in range(20)}
    return lambda x, y: (.92 if c[(x // 24, y // 24)] > .58 else .06) if 3 < x % 24 < 21 and 3 < y % 24 < 21 else 0.0
save('as-it-is', field(1), 480, 480)
save('otherwise', field(2), 480, 480)
# 6.13: logic as a reflexion of the world
def reflexion(x, y):
    h = 240 - 120 * fbm(x / 160 + 5, 1.7) - 40 * math.exp(-((x - 430) / 80) ** 2)
    if y < 240:
        return .9 - .5 * fbm(x / 60, y / 60) if y > h else .08 + .12 * y / 240
    yy = 480 - y + 3 * math.sin(y / 3.1)
    v = (.9 - .5 * fbm(x / 60, yy / 60) if yy > h else .08 + .12 * yy / 240) * .6
    return v if (y // 3) % 3 else v * .5
save('reflexion', reflexion)
# 6.342: a network of triangles and hexagons together
def kagome(x, y):
    on = False
    for k, (dx, dy) in enumerate([(1, 0), (.5, .866), (-.5, .866)]):
        v = (x * dy - y * dx + (32 if k == 0 else 0)) % 64
        if v < 2 or v > 62: on = True
    if on: return .9 if spots(x, y) else .03
    return .03 if spots(x, y) else .95
save('mesh-mixed', kagome)
# 6.4: all propositions are of equal value
save('equal', lambda x, y: .9 if math.hypot((x % 40) - 20, (y % 40) - 20) < 7 else .04)
# 6.43: the world of the happy, the world of the unhappy
def world(light, glow):
    def f(x, y):
        s = sphere(x, y, 240, 240, 170, light)
        if s is None: return max(.03, glow * math.exp(-(math.hypot(x - 240, y - 240) - 170) / 30))
        return min(1, s * (.55 + .45 * (fbm(x / 70, y / 70) > .47)))
    return f
save('happy', world((-.5, -.5, .7), .5), 480, 480)
save('unhappy', world((.75, .6, .1), 0), 480, 480)
# 6.521: the problem of life, vanishing
L6 = [[(random.uniform(120, 420), random.uniform(80, 400)) for _ in range(9)] for _ in range(6)]
def vanish(x, y):
    t = max(0, (x - 260) / 460)
    if t >= 1: return .03
    for path in L6:
        for a, b in zip(path, path[1:]):
            a2, b2 = (a[0] + 2.2 * (a[0] - 120), a[1]), (b[0] + 2.2 * (b[0] - 120), b[1])
            if line_dist(x, y, a2, b2) < 2.2 * (1 - t): return .03 + .9 * (1 - t) ** 1.5
    return .03
save('vanishing', vanish)
print('done')
