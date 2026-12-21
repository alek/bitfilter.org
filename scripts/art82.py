# Figures for article 6.09: python3 scripts/art82.py issues/6/articles/09/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo82_out.json and the
# same closed-form models as scripts/demo82.py.
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo82_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
X0, X1, Y0, Y1 = 50, W - 30, 30, H - 40      # plot box: y0 top, y1 bottom
def frame(d, xticks=(), yticks=()):
    d.line([(X0, Y1), (X1, Y1)], fill=110); d.line([(X0, Y0), (X0, Y1)], fill=110)
    for x in xticks: d.line([(x, Y0), (x, Y1)], fill=35)
    for y in yticks: d.line([(X0, y), (X1, y)], fill=35)
def poly(d, pts, fill, width=3, dots=False):
    d.line(pts, fill=fill, width=width)
    if dots:
        for x, y in pts[::max(1, len(pts) // 12)]: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=fill)

# Cover: eight runs as chains of square links, left to right; brightness decays link by link (p^n) and is restored
# at shared checkpoints (faint vertical ticks); each link may fail, ending that run (a small cross marks the break).
random.seed(6092)
im, d = new(4)
ticks = [30 + 40 * k for k in range(0, 18) if k % 6 == 5]
for t in ticks: d.line([(t - 6, 30), (t - 6, H - 30)], fill=90, width=3)
for row in range(8):
    y = 62 + row * 52; x, b = 30, 250.0
    while x < W - 30:
        if any(abs(x - t) < 20 for t in ticks): b = 250.0
        if random.random() < 0.05:
            d.line([(x + 2, y - 10), (x + 22, y + 10)], fill=int(b), width=5); d.line([(x + 2, y + 10), (x + 22, y - 10)], fill=int(b), width=5)
            break
        s = 12
        d.rectangle([x, y - s, x + 2 * s, y + s], outline=int(b), width=5)
        d.line([(x + 2 * s, y), (x + 2 * s + 16, y)], fill=int(b * 0.8), width=4)
        x += 2 * s + 16; b = max(50.0, b * 0.86)
im.save(f'{OUT}/cover.png')

# Compounding: success against task length (log scale, 1 to 10,000 steps) for p = 0.95, 0.99, 0.999, 0.9999,
# brightest for the most reliable; dashed (dotted) curve: p = 0.99 with a verifier of recall 0.99, fpr 0.05, 3 retries.
im, d = new()
def lx(n): return X0 + (X1 - X0) * math.log10(n) / 4
def ly(s): return Y1 - (Y1 - Y0) * s
frame(d, [lx(10 ** k) for k in range(1, 4)], [ly(0.5)])
for p, fill in ((0.95, 80), (0.99, 140), (0.999, 200), (0.9999, 250)):
    poly(d, [(lx(10 ** (k / 50)), ly(p ** (10 ** (k / 50)))) for k in range(0, 201)], fill)
v = [r for r in D['verifier'] if r['e'] == 0.01 and r['recall'] == 0.99 and r['fpr'] == 0.05 and r['retries'] == 3][0]
e, dd, f, r = 0.01, 0.99, 0.05, 3
acc_good, flag = (1 - e) * (1 - f), (1 - e) * f + e * dd
s = sum(acc_good * flag ** j for j in range(r + 1))
for k in range(0, 201, 4):
    n = 10 ** (k / 50); xx, yy = lx(n), ly(s ** n)
    d.ellipse([xx - 3, yy - 3, xx + 3, yy + 3], fill=230)
im.save(f'{OUT}/compound.png')

# pass@k (rising) and pass^k (falling) against k = 1..16 for the three task mixes: homogeneous (dim), moderately
# mixed (mid), polarized (bright); dotted markers on pass^k.
im, d = new()
def kx(k): return X0 + (X1 - X0) * math.log2(k) / 4
frame(d, [kx(k) for k in (2, 4, 8)], [ly(0.6)])
for p, fill in zip(D['passk'], (90, 160, 245)):
    rows = p['rows']
    poly(d, [(kx(r['k']), ly(r['pass_at_k'])) for r in rows], fill)
    poly(d, [(kx(r['k']), ly(r['pass_hat_k'])) for r in rows], fill, width=2, dots=True)
im.save(f'{OUT}/passk.png')

# Voting: accuracy against number of agents (1 to 25) for rho = 0 (bright), 0.2 (mid), 0.5 (dim); faint horizontal
# lines at the limits 1.0, 0.94 and 0.85. y axis from 0.6 to 1.0.
im, d = new()
def vx(m): return X0 + (X1 - X0) * (m - 1) / 24
def vy(a): return Y1 - (Y1 - Y0) * (a - 0.6) / 0.4
frame(d, [], [vy(v) for v in D['voting_limit'].values()])
for row, fill in zip(D['voting'], (250, 160, 90)):
    pts = [(vx(int(m)), vy(a)) for m, a in row['acc'].items()]
    poly(d, pts, fill, dots=True)
im.save(f'{OUT}/voting.png')
print('ok')
