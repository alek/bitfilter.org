# Figures for article 3.11: python3 scripts/art47.py issues/3/articles/11/images
# Greyscale, no text. Data from scripts/demo47_out.json.
import os, sys, math, json, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo47_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def dot(d, p, r, c): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)

# Cover: still horizontal strata (being), broken at one point by a rupture whose lines bend away (event).
im, d = new(); random.seed(15)
cx, cy = 470, 250
for k in range(23):
    y0 = 20 + k * 20
    pts = []
    for x in range(0, W + 1, 4):
        r = math.hypot(x - cx, y0 - cy)
        push = 2600 / (r + 25) if r < 330 else 0
        s = 1 if y0 >= cy else -1
        pts.append((x, y0 + s * push * math.exp(-((x - cx) / 160) ** 2)))
    d.line(pts, fill=[DIM, MID, AX][k % 3], width=3)
for i in range(60):
    a = random.random() * 2 * math.pi; r0 = random.randint(8, 18); r1 = r0 + random.randint(20, 70)
    d.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))], fill=HI, width=2)
dot(d, (cx, cy), 7, HI)
im.save(f'{OUT}/cover.png')

# Rates per year, 2010-2019 (dim bar) against 2020-2025 (bright bar), indexed so that 2010s = 1.
S = D['counts']['summary']
order = ['Badiou + event', 'Deleuze + event', 'Heidegger + Ereignis', 'ontology of events', 'saturated phenomenon', 'onto-theology',
         'open theism', 'process theology', 'process philosophy', 'divine simplicity', 'weak theology', 'classical theism']
im, d = new()
d.line([(40, 430), (700, 430)], fill=AX, width=4)
top = 2.0; fy = lambda v: 430 - v / top * 380
dashed(d, (40, fy(1)), (700, fy(1)), AX, 12, 2)
bw = 660 / len(order)
for i, k in enumerate(order):
    a = S[k]['2010-2019'] / 10; b = S[k]['2020-2025'] / 6; r = b / a
    x = 40 + i * bw
    d.rectangle([x + 8, fy(1), x + bw / 2 - 1, 430], fill=DIM)
    d.rectangle([x + bw / 2 + 1, fy(r), x + bw - 8, 430], fill=HI if r > 1.3 else MID)
im.save(f'{OUT}/rates.png')

# Membership graphs: a well-founded set (tree, left), Ω = {Ω} (self-loop, center), the event e = {x1, x2, e} (right).
im, d = new()
def arrow(p, q, c=MID, w=4):
    d.line([p, q], fill=c, width=w)
    a = math.atan2(q[1] - p[1], q[0] - p[0])
    for s in (-0.45, 0.45):
        d.line([q, (q[0] - 16 * math.cos(a + s), q[1] - 16 * math.sin(a + s))], fill=c, width=w)
def loop(c0, r, c=HI):
    d.arc([c0[0] - r, c0[1] - 2 * r - 8, c0[0] + r, c0[1] - 8], 120, 420, fill=c, width=5)
    arrow((c0[0] + r * 0.6, c0[1] - 2 * r + 2), (c0[0] + 12, c0[1] - 14), c, 4)
# left: {∅, {∅}}
A, B, Z = (120, 150), (170, 280), (120, 400)
arrow(A, (Z[0], Z[1] - 18)); arrow(A, (B[0] - 8, B[1] - 14)); arrow(B, (Z[0] + 12, Z[1] - 12))
for p in (A, B, Z): dot(d, p, 14, AX)
# center: Ω
O = (360, 300); loop(O, 50); dot(d, O, 16, HI)
# right: event e at site {x1, x2}
Ev, X1, X2 = (590, 220), (540, 400), (650, 380)
loop(Ev, 45); arrow(Ev, (X1[0] + 6, X1[1] - 18)); arrow(Ev, (X2[0] - 6, X2[1] - 18)); arrow(X2, (X1[0] + 18, X1[1] - 2), DIM, 3)
dot(d, X1, 12, AX); dot(d, X2, 12, AX); dot(d, Ev, 16, HI)
im.save(f'{OUT}/afa.png')
print('ok')
