# Figures for article 4.12: python3 scripts/art60.py issues/4/articles/12/images
# Greyscale, no text. Data from scripts/demo60_out.json; the cycle figure recomputes Claude's construction from Knuth's note.
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo60_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# Cover: a field of gliders drifting down-right, crossed by a few blue-red Hackenbush stalks rising from a ground line.
random.seed(60)
im, d = new()
G = [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]
s = 7
for gx in range(0, W, 60):
    for gy in range(0, H - 120, 60):
        if random.random() < 0.55:
            ox, oy = gx + random.randint(0, 20), gy + random.randint(0, 20)
            phase = random.random()
            for r, c in G:
                v = DIM if phase < 0.7 else MID
                d.rectangle([ox + c * s, oy + r * s, ox + c * s + s - 2, oy + r * s + s - 2], fill=v)
d.line([0, H - 60, W, H - 60], fill=AX, width=3)
for x0, stalk in ((90, 'BRRB'), (250, 'BBRBR'), (430, 'RBB'), (600, 'BRBRBR')):
    y = H - 60
    for k, ch in enumerate(stalk):
        y1 = y - 38
        d.line([x0, y, x0 + (6 if k % 2 else -6), y1], fill=HI if ch == 'B' else MID, width=6 if ch == 'B' else 3)
        d.ellipse([x0 - 4, y1 - 4, x0 + 4, y1 + 4], fill=HI); x0 += (6 if k % 2 else -6); y = y1
im.save(f'{OUT}/cover.png')

# Kayles: nim-values laid out in rows of 12; brightness = value. After n = 71 every column is constant.
g = D['grundy']['Kayles (0.77)']
# recompute the full sequence (the JSON stores only the first 40 values)
def mex(s):
    m = 0
    while m in s: m += 1
    return m
N = 240; K = [0] * N
for n in range(1, N):
    st = set()
    for k in (1, 2):
        if k <= n:
            r = n - k
            if r == 0: st.add(0)
            for a in range(0, r // 2 + 1): st.add(K[a] ^ K[r - a])
    K[n] = mex(st)
im, d = new()
cw, ch = 48, 20; x0, y0 = 72, 20
for n in range(N):
    r, c = divmod(n, 12)
    v = int(30 + 215 * K[n] / 8)
    d.rectangle([x0 + c * cw, y0 + r * ch, x0 + c * cw + cw - 4, y0 + r * ch + ch - 4], fill=v)
yb = y0 + (72 // 12) * ch - 2
d.line([x0 - 10, yb, x0 + 12 * cw + 4, yb], fill=HI, width=2)
im.save(f'{OUT}/kayles.png')

# Gosper gun: population of the left region over 240 generations (it climbs by 5 cells, one glider, every 30 steps).
P = D['life']['gun_population']
im, d = new()
lo, hi = min(P), max(P)
pts = [(60 + i * (W - 100) / (len(P) - 1), H - 50 - (H - 100) * (p - lo) / (hi - lo)) for i, p in enumerate(P)]
d.line([60, H - 50, W - 40, H - 50], fill=AX); d.line([60, 50, 60, H - 50], fill=AX)
for t in range(0, len(P), 30): d.line([pts[t][0], H - 50, pts[t][0], 50], fill=DIM)
d.line(pts, fill=HI, width=2)
im.save(f'{OUT}/gun.png')

# Pentominoes: the first 6x10 solution found by Algorithm X, each piece a different grey.
sol = D['pentomino']['first']
names = sorted(set(''.join(sol)))
shade = {n: 40 + int(200 * i / (len(names) - 1)) for i, n in enumerate(names)}
im, d = new()
cs = 64; ox, oy = (W - 10 * cs) // 2, (H - 6 * cs) // 2
for r, row in enumerate(sol):
    for c, ch_ in enumerate(row):
        d.rectangle([ox + c * cs, oy + r * cs, ox + c * cs + cs - 1, oy + r * cs + cs - 1], fill=shade[ch_])
for r, row in enumerate(sol):  # piece borders
    for c, ch_ in enumerate(row):
        x, y = ox + c * cs, oy + r * cs
        if c + 1 < 10 and row[c + 1] != ch_: d.line([x + cs, y, x + cs, y + cs], fill=0, width=5)
        if r + 1 < 6 and sol[r + 1][c] != ch_: d.line([x, y + cs, x + cs, y + cs], fill=0, width=5)
im.save(f'{OUT}/pentomino.png')

# Look-and-say: ratio of successive lengths against Conway's constant (horizontal line).
L = D['look_and_say']['lengths']; lam = D['look_and_say']['conway_constant']
R = [L[k + 1] / L[k] for k in range(len(L) - 1)]
im, d = new()
def yv(v): return H - 50 - (H - 100) * (v - 0.9) / (2.1 - 0.9)
d.line([60, H - 50, W - 40, H - 50], fill=AX); d.line([60, 50, 60, H - 50], fill=AX)
d.line([60, yv(lam), W - 40, yv(lam)], fill=MID, width=1)
pts = [(60 + k * (W - 100) / (len(R) - 1), yv(min(2.1, max(0.9, r)))) for k, r in enumerate(R)]
d.line(pts, fill=HI, width=2)
for x, y in pts: d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=HI)
im.save(f'{OUT}/lookandsay.png')

# Claude's cycles for m = 7: each of the three Hamiltonian cycles drawn in "fiber" layout.
# Panel c: vertex (i,j,k) placed at column i + 8*k... instead, the cycle's visiting order t (0..342) is shown as brightness
# at position (i, j) inside the k-th small square; a smooth gradient inside each block shows the cycle sweeping coordinates.
m = 7
def cycle(c):
    i = j = k = 0; order = {}
    for t in range(m ** 3):
        order[(i, j, k)] = t
        s = (i + j + k) % m
        if s == 0: dd = '012' if j == m - 1 else '210'
        elif s == m - 1: dd = '210' if i == 0 else '120'
        else: dd = '201' if i == m - 1 else '102'
        x = [i, j, k]; x[int(dd[c])] = (x[int(dd[c])] + 1) % m; i, j, k = x
    return order
im, d = new()
cell = 13; bw = m * cell + 6
for c in range(3):
    order = cycle(c)
    for k in range(m):
        bx = 18 + k * (bw + 3); by = 40 + c * (m * cell + 60)
        for (i, j, kk), t in order.items():
            if kk != k: continue
            v = int(25 + 225 * t / (m ** 3 - 1))
            d.rectangle([bx + j * cell, by + i * cell, bx + j * cell + cell - 2, by + i * cell + cell - 2], fill=v)
im.save(f'{OUT}/cycles.png')

# The new puzzle: Grundy values of "two-power or split" for n < 400; zeros (second-player wins) drawn bright and tall.
from itertools import count
def g_puzzle(N):
    gg = [0] * N
    for n in range(1, N):
        st = set(); p = 1
        while p <= n: st.add(gg[n - p]); p *= 2
        for a in range(1, (n + 1) // 2):
            if a != n - a: st.add(gg[a] ^ gg[n - a])
        gg[n] = mex(st)
    return gg
GP = g_puzzle(400)
im, d = new()
mx = max(GP)
for n, v in enumerate(GP):
    x = 40 + n * (W - 80) / 400
    if v == 0 and n > 0: d.line([x, H - 40, x, 40], fill=HI, width=2)
    else: d.line([x, H - 40, x, H - 40 - (H - 120) * v / mx * 0.6], fill=DIM, width=1)
im.save(f'{OUT}/puzzle.png')
print('ok')
