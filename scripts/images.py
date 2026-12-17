# Draws the sample images as 8-bit greyscale PNGs: python3 scripts/images.py issues/01/images
import math, random, struct, sys, zlib
W, H = 720, 480
def save(name, f):
    rows = bytearray()
    for y in range(H):
        rows.append(0)
        for x in range(W):
            rows.append(max(0, min(255, int(255 * f(x, y)))))
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(bytes(rows), 9)) + chunk(b'IEND', b'')
    open(f'{sys.argv[1]}/{name}.png', 'wb').write(data)
def escape(zx, zy, cx, cy, limit=70):
    for i in range(limit):
        zx, zy = zx * zx - zy * zy + cx, 2 * zx * zy + cy
        if zx * zx + zy * zy > 4: return max(0, i + 1 - math.log2(max(1.0001, math.log2(zx * zx + zy * zy)))) / limit
    return 0
random.seed(7)
grid = [[random.random() for _ in range(64)] for _ in range(64)]
def noise(x, y):
    xi, yi = int(math.floor(x)), int(math.floor(y)); u, v = x - xi, y - yi
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    g = lambda a, b: grid[b % 64][a % 64]
    return (g(xi, yi) * (1 - u) + g(xi + 1, yi) * u) * (1 - v) + (g(xi, yi + 1) * (1 - u) + g(xi + 1, yi + 1) * u) * v
def fbm(x, y): return sum(noise(x * 2 ** i, y * 2 ** i) / 2 ** (i + 1) for i in range(5))
save('ramp', lambda x, y: x / (W - 1))
save('mandelbrot', lambda x, y: min(1, escape(0, 0, -2.3 + x / W * 3.3, -1.1 + y / H * 2.2) ** .45 * 1.3))
save('julia', lambda x, y: min(1, escape(-1.6 + x / W * 3.2, -1.07 + y / H * 2.14, -0.8, 0.156) ** .5 * 1.4))
save('clouds', lambda x, y: max(0, min(1, (fbm(x / 170, y / 170) - .28) * 2.4)))
save('waves', lambda x, y: .5 + .25 * math.sin(math.hypot(x - 220, y - 200) / 11) + .25 * math.sin(math.hypot(x - 500, y - 300) / 11))
def dunes(x, y):
    for i in range(6):
        ridge = H * (.25 + i * .13) + 46 * math.sin(x / (150 - i * 15) + i * 1.7) + 26 * fbm(x / 200, i * 3.1)
        if y < ridge: return max(.04, (.95 - i * .15) - (ridge - y) / 900) if i else min(1, .55 + y / 500)
    return .05
save('dunes', dunes)
def carpet(x, y):
    a, b = int(x * 729 / W), int(y * 729 / W)
    while a or b:
        if a % 3 == 1 and b % 3 == 1: return .12
        a //= 3; b //= 3
    return .9
save('carpet', carpet)
balls = [(190, 300, 130), (430, 210, 170), (620, 370, 80)]
def spheres(x, y):
    for cx, cy, r in sorted(balls, key=lambda b: -b[2]):
        u, v = (x - cx) / r, (y - cy) / r
        d = u * u + v * v
        if d < 1:
            return max(.02, (-.6 * u - .55 * v + .58 * math.sqrt(1 - d)) * .98)
    return .22 + y / H * .2
save('spheres', spheres)
