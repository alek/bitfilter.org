# Figures for article 23 (economics of AI agents): python3 scripts/art23.py issues/23/images
# Greyscale, no text. Data figures read scripts/ec_data.json (ec23.py).
import json, os, sys, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'ec_data.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
x0, x1, yb, yt = 70, 680, 430, 40
def dashed(d, p0, p1, c=AX, step=14, w=4):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def axes(d): d.line([(x0, yb), (x1, yb)], fill=AX, width=4); d.line([(x0, yb), (x0, yt)], fill=AX, width=4)
def dot(d, p, r=8, c=HI): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def sq(d, p, r=8, c=HI): d.rectangle([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)

# Cover: a network of nodes (agents) exchanging along edges; a few bright transactions.
random.seed(23); im, d = new()
nodes = [(random.uniform(40, 680), random.uniform(40, 440)) for _ in range(60)]
for i, p in enumerate(nodes):
    near = sorted(nodes, key=lambda q: (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)[1:3]
    for q in near: d.line([p, q], fill=215, width=4)
for p in nodes: dot(d, p, 6, 200)
hot = random.sample(nodes, 8)
for p in hot:
    q = min((n for n in nodes if n != p), key=lambda q: (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)
    d.line([p, q], fill=HI, width=7); dot(d, p, 12); dot(d, q, 12)
im.save(f'{OUT}/cover.png')

# A: prices vs mu: Nash (dashed), monopoly (dashed upper), learned (bright with dots). x positions for mu = .5,.25,.1,.05.
A = D['A']; mus = [.5, .25, .1, .05]
im, d = new(); axes(d)
X = lambda i: x0 + 60 + i * (x1 - x0 - 120) / 3; Y = lambda p: yb - (p - 1.0) / 1.3 * (yb - yt)
dashed(d, (x0, Y(1.0) - 3), (x1, Y(1.0) - 3), AX)
rows = [[r for r in A if r['mu'] == m] for m in mus]
pn = [(X(i), Y(r[0]['p_nash'])) for i, r in enumerate(rows)]
pm = [(X(i), Y(r[0]['p_mon'])) for i, r in enumerate(rows)]
pl = [(X(i), Y(sum(x['price'] for x in r) / len(r))) for i, r in enumerate(rows)]
for i in range(3): dashed(d, pn[i], pn[i + 1], MID, w=5); dashed(d, pm[i], pm[i + 1], MID, w=5)
for p in pn: sq(d, p, 8, MID)
for p in pm: sq(d, p, 8, MID)
for i, r in enumerate(rows):  # individual sessions as small dots
    for x in r: dot(d, (X(i) + random.uniform(-14, 14), Y(x['price'])), 4, 200)
d.line(pl, fill=HI, width=7)
for p in pl: dot(d, p, 11)
im.save(f'{OUT}/collusion.png')

# B: Varian: mean posted price (captive pay) and mean minimum (agent shoppers pay), n = 2 and 5, vs lam.
B = D['B']
im, d = new(); axes(d)
X = lambda l: x0 + l * (x1 - x0); Y = lambda p: yb - p * (yb - yt)
dashed(d, (x0, Y(1)), (x1, Y(1)), AX)
for n, w in [(2, 5), (5, 8)]:
    rs = sorted([r for r in B if r['n'] == n], key=lambda r: r['lam'])
    d.line([(X(r['lam']), Y(r['mean_price'])) for r in rs], fill=HI, width=w)
    pts = [(X(r['lam']), Y(r['mean_min'])) for r in rs]
    for i in range(len(pts) - 1): dashed(d, pts[i], pts[i + 1], HI, step=12, w=w)
im.save(f'{OUT}/varian.png')

# C: correlation between letter and ability (bright) and share pooled (dashed), vs the AI floor b.
Cr = D['C']
im, d = new(); axes(d)
X = lambda b: x0 + b / .5 * (x1 - x0); Y = lambda v: yb - v * (yb - yt)
d.line([(X(r['b']), Y(max(r['corr'], 0))) for r in Cr], fill=HI, width=7)
for r in Cr: dot(d, (X(r['b']), Y(max(r['corr'], 0))), 8)
pts = [(X(r['b']), Y(r['pooled'])) for r in Cr]
for i in range(len(pts) - 1): dashed(d, pts[i], pts[i + 1], MID, w=5)
im.save(f'{OUT}/signal.png')
print('ok')

# Crawl-to-referral ratios, Cloudflare, July 2025 (pages crawled per referred visit), log scale: Google 5.4, Perplexity 194.8, OpenAI 1,091, Anthropic 38,066.
im, d = new(); d.line([(x0, yb), (x1, yb)], fill=AX, width=4)
vals = [5.4, 194.8, 1091, 38066]
for k in range(1, 6): dashed(d, (x0, yb - k / 4.8 * (yb - yt)), (x1, yb - k / 4.8 * (yb - yt)), AX, w=2)
bw = (x1 - x0) / len(vals)
for i, v in enumerate(vals):
    h = math.log10(v) / 4.8 * (yb - yt)
    d.rectangle([x0 + i * bw + 30, yb - h, x0 + (i + 1) * bw - 30, yb], fill=HI)
im.save(f'{OUT}/crawl.png')
print('ok2')

# METR 50% time horizon (minutes, log) vs release date (months since Jan 2025): Claude 3.7 Sonnet Feb 2025 ~50; GPT-5 Aug 2025 203;
# Claude Opus 4.5 Nov 2025 293; Claude Opus 4.6 Feb 2026 719; Claude Mythos Preview Apr 2026 1045 (above the 16 h reliability limit).
im, d = new(); axes(d)
pts = [(1.8, 50), (7.2, 203), (10.8, 293), (13.2, 719), (15.2, 1045)]
X = lambda m: x0 + (m - 1) / 15.5 * (x1 - x0); Y = lambda mins: yb - (math.log10(mins) - math.log10(30)) / (math.log10(1440) - math.log10(30)) * (yb - yt)
for h in (60, 240, 960): dashed(d, (x0, Y(h)), (x1, Y(h)), AX, w=3)
P = [(X(m), Y(v)) for m, v in pts]
d.line(P[:-1], fill=HI, width=6); dashed(d, P[-2], P[-1], HI, w=6)
for i, p in enumerate(P): (dot(d, p, 11) if i < len(P) - 1 else d.ellipse([p[0] - 11, p[1] - 11, p[0] + 11, p[1] + 11], outline=HI, width=5))
im.save(f'{OUT}/horizon.png')
print('ok3')
