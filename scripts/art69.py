# Figures for article 5.09: python3 scripts/art69.py issues/5/articles/09/images
# Greyscale, no text. Data from scripts/demo69_out.json (scripts/demo69.py); the cover is an original composition.
import os, sys, json, math, random, itertools
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo69_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: a sphere drawn as concentric latitude rings whose points come loose toward the right edge,
# the closed figure of the One giving way to scattered, unequal points.
random.seed(69)
im, d = new(10)
cx, cy, R = 300, 240, 190
for k in range(1, 24):
    lat = -math.pi / 2 + k * math.pi / 24
    r = R * math.cos(lat); y = cy + R * math.sin(lat) * 0.92
    n = int(14 + 120 * r / R)
    for i in range(n):
        th = 2 * math.pi * i / n
        x = cx + r * math.cos(th); yy = y + r * math.sin(th) * 0.18
        drift = max(0.0, (x - cx) / R + 0.15)
        x += drift ** 2.2 * random.uniform(0, 260); yy += drift ** 2 * random.gauss(0, 40)
        s = 1.4 if drift < 0.6 else random.choice([0.8, 1.2, 2.2])
        v = int(235 - 120 * max(0, drift - 0.4)) if x < W else 0
        d.ellipse([x - s, yy - s, x + s, yy + s], fill=max(60, v))
im = im.filter(ImageFilter.GaussianBlur(0.4))
im.save(f'{OUT}/cover.png')

# Counts: works per year in OpenAlex, 1985-2024, six terms as small multiples (each scaled to its own peak).
terms = ['postmetaphysical', 'weak thought', 'metaontology', 'metametaphysics', 'postsecular', 'metamodernism']
im, d = new()
cols, rows = 3, 2; pw, ph = (W - 40) / cols, (H - 40) / rows
for i, t in enumerate(terms):
    v = {int(y): c for y, c in D['openalex'][t].items()}
    ys = list(range(1985, 2025)); mx = max(v.get(y, 0) for y in ys) or 1
    ox = 20 + (i % cols) * pw; oy = 20 + (i // cols) * ph
    base = oy + ph - 24
    d.line([ox + 8, base, ox + pw - 12, base], fill=DIM)
    for dec in (1990, 2000, 2010, 2020):
        xx = ox + 8 + (pw - 20) * (dec - 1985) / 40; d.line([xx, base, xx, base + 5], fill=AX)
    bw = (pw - 20) / len(ys)
    for j, y in enumerate(ys):
        hgt = (ph - 50) * v.get(y, 0) / mx
        d.rectangle([ox + 8 + j * bw, base - hgt, ox + 8 + (j + 1) * bw - 2, base], fill=HI if y >= 2015 else MID)
im.save(f'{OUT}/counts.png')

# Putnam's world: three simples counted four ways. Panels left to right: nihilism (3), contact rule (4),
# universalism (7), universalism plus the null object (8). Rings around groups mark the counted objects.
im, d = new()
pts = [(0.30, 0.42), (0.52, 0.40), (0.42, 0.70)]
def panel(ox, groups, null=False):
    pw = W / 4
    P = [(ox + pw * x, 70 + 340 * y) for x, y in pts]
    for g in groups:
        xs = [P[i][0] for i in g]; ys = [P[i][1] for i in g]
        cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
        r = 18 + max(math.hypot(x - cx, y - cy) for x, y in zip(xs, ys)) + 6 * len(g)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=MID if len(g) > 1 else HI, width=2)
    for x, y in P: d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=HI)
    if null: d.ellipse([ox + pw * 0.45 - 5, 440 - 5, ox + pw * 0.45 + 5, 440 + 5], outline=HI, width=2)
singles = [(0,), (1,), (2,)]
allsets = [c for n in (1, 2, 3) for c in itertools.combinations(range(3), n)]
panel(0, singles); panel(W / 4, singles + [(0, 1)]); panel(W / 2, allsets); panel(3 * W / 4, allsets, null=True)
for k in (1, 2, 3): d.line([k * W / 4, 40, k * W / 4, H - 30], fill=40)
im.save(f'{OUT}/putnam.png')
print('ok')
