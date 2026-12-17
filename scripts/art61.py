# Figures for article 5.01: python3 scripts/art61.py issues/5/articles/01/images
# Greyscale, no text. Data from scripts/demo61_out.json; the cover is an original composition.
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo61_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

# Cover: dazzle stripes broken across a grid, with a square maze corridor spiraling inward on the right.
random.seed(61)
im, d = new()
for i in range(-20, 40):
    x0 = i * 26
    poly = [(x0, 0), (x0 + 13, 0), (x0 + 13 - 300, H), (x0 - 300, H)]
    if (i // 3) % 2 == 0: d.polygon(poly, fill=HI)
for gx in range(0, 380, 60):  # break the stripes in blocks with offset
    for gy in range(0, H, 60):
        if random.random() < 0.35:
            crop = im.crop((gx, gy, gx + 60, gy + 60)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            im.paste(crop, (gx, gy))
d.rectangle([380, 0, W, H], fill=BG)
cx, cy, step = 550, 240, 16
x, y, L, k = cx - 150, cy - 150, 300, 0
while L > 10:  # square spiral corridor
    pts = [(x, y), (x + L, y), (x + L, y + L), (x + step, y + L), (x + step, y + step * 2)]
    d.line(pts, fill=MID if k % 2 else AX, width=3)
    x, y, L, k = x + step, y + step * 2, L - step * 2, k + 1
d.rectangle([cx - 4, cy + 2, cx + 4, cy + 10], fill=HI)
im.save(f'{OUT}/cover.png')

# Watermark: mean z against fraction of words resampled.
Wm = D['watermark']; P = Wm['paraphrase']
im, d = new()
xs = sorted(float(k) for k in P)
def px(f): return 70 + (W - 120) * f / 0.6
def py(z): return H - 50 - (H - 100) * z / 16
d.line([70, H - 50, W - 50, H - 50], fill=AX); d.line([70, 50, 70, H - 50], fill=AX)
for f in xs: d.line([px(f), H - 50, px(f), H - 44], fill=AX)
for z in (4, 8, 12, 16): d.line([64, py(z), 70, py(z)], fill=AX)
for xx in range(70, W - 50, 12): d.line([xx, py(4), xx + 6, py(4)], fill=MID)
pts = [(px(f), py(P[str(f) if str(f) in P else f'{f:.1f}']['mean_z'])) for f in xs]
d.line(pts, fill=HI, width=3)
for x_, y_ in pts: d.ellipse([x_ - 5, y_ - 5, x_ + 5, y_ + 5], fill=HI)
d.line([70, py(Wm['human']['mean_z']), W - 50, py(Wm['human']['mean_z'])], fill=DIM, width=2)
im.save(f'{OUT}/watermark.png')

# Tarpit: stacked bars of generated (dark) and real (light) fetches per crawler.
T = D['tarpit']['crawlers']; order = ['robots', 'bfs', 'dfs', 'guarded']
im, d = new()
d.line([60, H - 50, W - 40, H - 50], fill=AX)
mx = max(T[k]['fetched'] for k in order)
for i, k in enumerate(order):
    x0 = 100 + i * 150; bw = 90
    hr = (H - 110) * T[k]['real_pages'] / mx; hg = (H - 110) * T[k]['generated_pages'] / mx
    d.rectangle([x0, H - 50 - hr, x0 + bw, H - 50], fill=HI)
    d.rectangle([x0, H - 50 - hr - hg, x0 + bw, H - 50 - hr], fill=DIM, outline=AX)
im.save(f'{OUT}/tarpit.png')

# Canary: exposure against repetitions.
if 'canary' in D:
    C = D['canary']; reps = C['reps']
    im, d = new()
    def cx_(i): return 90 + (W - 160) * i / (len(reps) - 1)
    def cy_(e): return H - 50 - (H - 100) * e / 16.6
    d.line([70, H - 50, W - 50, H - 50], fill=AX); d.line([70, 50, 70, H - 50], fill=AX)
    d.line([70, cy_(16.6), W - 50, cy_(16.6)], fill=DIM)
    means = []
    for i, r in enumerate(reps):
        es = [run['canaries'][str(r)]['exposure'] for run in C['runs']]
        for e in es: d.ellipse([cx_(i) - 5, cy_(e) - 5, cx_(i) + 5, cy_(e) + 5], outline=MID, width=2)
        means.append((cx_(i), cy_(sum(es) / len(es))))
    d.line(means, fill=HI, width=3)
    im.save(f'{OUT}/canary.png')

# Rates: OpenAlex counts per year, log scale.
OA = D.get('openalex', {})
if OA:
    im, d = new(); years = list(range(2014, 2027))
    def rx(y): return 60 + (W - 100) * (y - 2014) / 12
    def ry(c): return H - 50 - (H - 100) * math.log10(max(c, 1)) / 4.5
    d.line([60, H - 50, W - 40, H - 50], fill=AX); d.line([60, 50, 60, H - 50], fill=AX)
    for k in range(5): d.line([54, ry(10 ** k), 60, ry(10 ** k)], fill=AX)
    bright = {'prompt injection', 'LLM watermark', 'text watermarking'}
    for ph, cnt in OA.items():
        pts = [(rx(y), ry(cnt.get(str(y), 0))) for y in years]
        d.line(pts, fill=HI if ph in bright else MID if ph in ('adversarial examples', 'data poisoning') else DIM, width=3 if ph in bright else 2)
    im.save(f'{OUT}/rates.png')
print('ok')
