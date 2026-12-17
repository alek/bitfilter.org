# Figures for article 4.04: python3 scripts/art52.py issues/4/articles/04/images
# Greyscale, no text. Original compositions and charts from scripts/demo52_out.json; no artwork is reproduced.
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageOps
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo52_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# Cover: browser windows nested and cascading, each a degraded copy of the one before (circulation as erosion).
random.seed(304)
im, d = new()
x, y, w, h = 70, 50, 580, 380
for k in range(9):
    tone = max(40, 245 - k * 24)
    d.rectangle([x, y, x + w, y + h], outline=tone, width=3)
    d.line([x, y + 22, x + w, y + 22], fill=tone, width=2)
    for j in range(3): d.ellipse([x + 8 + j * 16, y + 7, x + 18 + j * 16, y + 17], outline=tone, width=2)
    # content: horizontal bands that lose resolution with each copy
    step = 4 + k * 5
    for yy in range(y + 30, y + h - 8, step):
        if random.random() < 0.55:
            x0 = x + 10 + random.randint(0, w // 3)
            d.rectangle([x0, yy, min(x + w - 10, x0 + random.randint(40, w // 2)), yy + max(1, step // 2)], fill=tone // 2 + 20)
    x += 18; y += 12; w -= 30; h -= 22
im.save(f'{OUT}/cover.png')

# Erosion: five generations of the demo's test image side by side, top to bottom 0, 1, 5, 20, 100 shares.
im, d = new()
gens = [0, 1, 5, 20, 100]
cw = (W - 60) // 5
for i, g in enumerate(gens):
    src = Image.open(f'{HERE}/demo52_img/gen{g:03d}.png').convert('L')
    crop = src.crop((300, 180, 368, 248)).resize((cw - 8, cw - 8), Image.NEAREST)
    im.paste(crop, (30 + i * cw + 4, (H - cw) // 2))
    d.rectangle([30 + i * cw + 3, (H - cw) // 2 - 1, 30 + i * cw + cw - 4, (H - cw) // 2 + cw - 8], outline=AX, width=1)
im.save(f'{OUT}/erosion.png')

# Rates: for each phrase, two bars, 2010-14 and 2023-25 works per year (log scale), sorted by the later rate.
im, d = new()
P = [c for c in D['counts']['phrases'] if c['phrase'] not in ('poor image', 'new aesthetic', 'avant-garde')]
P.sort(key=lambda c: c['r2023_25'])
n = len(P); bw = (W - 80) / n
def ly(v): return H - 40 - (H - 80) * math.log10(max(v, 0.1) / 0.1) / math.log10(400 / 0.1)
d.line([40, H - 40, W - 30, H - 40], fill=AX, width=2)
for v in (1, 10, 100):
    for xx in range(40, W - 30, 14): d.line([xx, ly(v), xx + 6, ly(v)], fill=DIM, width=1)
for k, c in enumerate(P):
    x0 = 40 + k * bw
    d.rectangle([x0 + 4, ly(c['r2010_14']), x0 + bw / 2 - 1, H - 40], fill=DIM)
    d.rectangle([x0 + bw / 2 + 1, ly(c['r2023_25']), x0 + bw - 4, H - 40], fill=HI if c['phrase'] in ('AI art', 'AI-generated art', 'generative art') else MID)
im.save(f'{OUT}/rates.png')

# Share of avant-garde and contemporary-art works that mention AI, 2000-2025.
im, d = new(); C = D['cooccurrence']
def X(y): return 50 + (W - 90) * (y - 2000) / 25
def Y(s): return H - 40 - (H - 80) * s / 0.055
d.line([50, H - 40, W - 30, H - 40], fill=AX, width=2); d.line([50, 30, 50, H - 40], fill=AX, width=2)
for s in (0.01, 0.02, 0.03, 0.04, 0.05): d.line([44, Y(s), 56, Y(s)], fill=AX, width=2)
for yr in range(2000, 2026, 5): d.line([X(yr), H - 40, X(yr), H - 32], fill=AX, width=2)
for base, col, wid in (('contemporary art', HI, 4), ('avant-garde', MID, 3)):
    pts = [(X(int(y)), Y(v['share'])) for y, v in sorted(C[base].items()) if v['share'] is not None]
    d.line(pts, fill=col, width=wid)
    for p in pts: d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=col)
im.save(f'{OUT}/share.png')

# Post-internet curve: works per year mentioning "post-internet" or "postinternet", 2005-2025.
im, d = new()
a = D['counts']['phrases']; pi = {c['phrase']: c['by_year'] for c in a}
yrs = list(range(2005, 2026))
vals = [pi['post-internet'].get(str(y), 0) + pi['postinternet'].get(str(y), 0) for y in yrs]
ai = [pi['AI art'].get(str(y), 0) for y in yrs]
top = max(max(vals), 1)
bw = (W - 80) / len(yrs)
d.line([40, H - 40, W - 30, H - 40], fill=AX, width=2)
for i, v in enumerate(vals):
    x0 = 40 + i * bw
    d.rectangle([x0 + 3, H - 40 - (H - 100) * v / top, x0 + bw - 3, H - 40], fill=MID)
im.save(f'{OUT}/postinternet.png')
print('ok', max(vals), vals)
