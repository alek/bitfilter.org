# Figures for article 5.02: python3 scripts/art62.py issues/5/articles/02/images
# Greyscale, no text. Mosaics come from scripts/demo62.py (scripts/demo62_mosaics/); the cover is an original composition.
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo62_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: torn paper layers (décollage). Strips of halftone, ruled and blank paper, each with a ragged edge,
# overlapped and partly torn away to show the layer beneath.
random.seed(62)
im, d = new(18)
def ragged(x0, y0, x1, y1, amp):
    pts = []
    n = 26
    for i in range(n + 1): pts.append((x0 + (x1 - x0) * i / n, y0 + random.uniform(-amp, amp)))
    for i in range(n, -1, -1): pts.append((x0 + (x1 - x0) * i / n, y1 + random.uniform(-amp, amp)))
    return pts
def layer(kind, poly, tone):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    tex = Image.new('L', (W, H), tone); t = ImageDraw.Draw(tex)
    if kind == 'dots':
        for y in range(0, H, 9):
            for x in range(0, W, 9):
                r = 1 + 3 * (0.5 + 0.5 * math.sin(x / 47 + y / 31))
                t.ellipse([x - r, y - r, x + r, y + r], fill=255 - tone // 2)
    elif kind == 'rule':
        for y in range(0, H, 14): t.line([0, y, W, y], fill=max(0, tone - 90), width=2)
    elif kind == 'type':
        for y in range(10, H, 22):
            x = random.randint(-20, 0)
            while x < W:
                w = random.randint(6, 40); t.rectangle([x, y, x + w, y + 8], fill=max(0, tone - 120)); x += w + random.randint(5, 12)
    im.paste(tex, (0, 0), m.filter(ImageFilter.GaussianBlur(0.6)))
layer('type', ragged(-10, 40, 470, 300, 10), 210)
layer('dots', [(330, -10), (760, -10), (760, 330), (300, 360)], 90)
layer('rule', ragged(120, 250, 640, 420, 14), 235)
layer('flat', ragged(-10, 330, 380, 500, 18), 45)
layer('type', ragged(430, 300, 760, 470, 12), 150)
for _ in range(9):  # tears: small gaps that expose the dark ground
    x, y = random.randint(40, 680), random.randint(40, 440)
    d.polygon([(x + random.randint(-40, 40), y + random.randint(-14, 14)) for _ in range(6)], fill=18)
im.save(f'{OUT}/cover.png')

# Mosaics: target and four reconstructions from cuttings of two other images.
M = f'{HERE}/demo62_mosaics'
im, d = new()
cells = [('target', 0, 0)] + [(f'mosaic_{r["patch"]}', i % 3, i // 3) for i, r in enumerate(D['mosaic'], start=1)]
cw, ch = 240, 240
for name, cx, cy in cells:
    t = Image.open(f'{M}/{name}.png')
    t = t.resize((round(t.width * 216 / t.height), 216), Image.NEAREST)
    im.paste(t, (cx * cw + (cw - t.width) // 2, cy * ch + 12))
# sixth cell: the two source images (the corpus), small
for k, (name, top) in enumerate((('corpus_wave', 20), ('corpus_earth', 130))):
    t = Image.open(f'{M}/{name}.png'); t = t.resize((round(t.width * 100 / t.height), 100), Image.LANCZOS)
    im.paste(t, (2 * cw + (cw - t.width) // 2, ch + top))
im.save(f'{OUT}/mosaic.png')

# Attribution: for each patch size, correlation with the target (bright) and normalized attribution entropy (gray),
# and the share of the most-used cutting (dim).
R = D['mosaic']
im, d = new()
x0, y0, y1 = 80, 60, H - 60
d.line([x0 - 10, y1, W - 40, y1], fill=AX); d.line([x0 - 10, y0, x0 - 10, y1], fill=AX)
for k in range(5): d.line([x0 - 16, y1 - (y1 - y0) * k / 4, x0 - 10, y1 - (y1 - y0) * k / 4], fill=AX)
gw = (W - 40 - x0) / len(R)
for i, r in enumerate(R):
    gx = x0 + i * gw + 18
    vals = [(r['corr'], HI), (r['entropy_bits'] / r['max_entropy_bits'], MID), (r['top_share'], DIM)]
    for j, (v, c) in enumerate(vals):
        bx = gx + j * 38
        d.rectangle([bx, y1 - (y1 - y0) * v, bx + 30, y1], fill=c)
im.save(f'{OUT}/attribution.png')
print('ok')
