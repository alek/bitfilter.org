# Draws the sample image: a lit sphere with craters, as an 8-bit greyscale PNG.
import math, random, struct, sys, zlib
W, H = 1200, 800
random.seed(74)
cx, cy, R = W * .56, H * .5, H * .44
craters = [(random.uniform(-.95, .95), random.uniform(-.95, .95), random.uniform(.015, .13)) for _ in range(150)]
craters = [c for c in craters if c[0]**2 + c[1]**2 < 1]
L = (-.72, -.42, .55)
n = math.sqrt(sum(v * v for v in L)); L = tuple(v / n for v in L)
rows = bytearray()
for y in range(H):
    rows.append(0)
    for x in range(W):
        u, v = (x - cx) / R, (y - cy) / R
        d = u * u + v * v
        if d >= 1:
            rows.append(0); continue
        z = math.sqrt(1 - d)
        nx, ny, shade = u, v, 1.0
        for a, b, r in craters:
            dx, dy = u - a, v - b
            q = math.hypot(dx, dy) / r
            if q < 1.25:
                push = (q - 1) * .55 if q < 1 else (1.25 - q) * -.8
                nx += dx / (q * r + 1e-6) * push * .5
                ny += dy / (q * r + 1e-6) * push * .5
                if q < 1: shade *= .86
        m = math.sqrt(nx * nx + ny * ny + z * z)
        lit = max(0, (nx * L[0] + ny * L[1] + z * L[2]) / m)
        rows.append(min(255, int(255 * lit ** .85 * shade)))
def chunk(t, d):
    return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(bytes(rows), 9)) + chunk(b'IEND', b'')
open(sys.argv[1], 'wb').write(png)
