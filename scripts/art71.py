# Figures for article 5.11: python3 scripts/art71.py issues/5/articles/11/images
# Greyscale, no text, like the other bitfilter figures; captions carry the labels. Data: scripts/demo71_out.json.
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo71_out.json')))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 140, 70, 170, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
L, R, T, B = 70, 690, 40, 430
def axes(d):
    d.line([(L, B), (R, B)], fill=AX, width=2); d.line([(L, T), (L, B)], fill=AX, width=2)

def bars(name, vals, shades, ref=None):
    im, d = new(); axes(d)
    mx = max(vals + ([ref] if ref else [])) * 1.05
    n = len(vals); w = (R - L) / n
    for i, (v, s) in enumerate(zip(vals, shades)):
        x0 = L + i * w + w * 0.18; x1 = L + (i + 1) * w - w * 0.18
        d.rectangle([x0, B - (B - T) * v / mx, x1, B - 1], fill=s)
    if ref:
        y = B - (B - T) * ref / mx
        for x in range(L, R, 12): d.line([(x, y), (x + 6, y)], fill=MID, width=1)
    im.save(f'{OUT}/{name}.png')

# 1. dedup: total, file-level unique, fixed 4 KiB unique, CDC unique
dd = D['dedup']
bars('dedup', [dd['total'], dd['file_unique'], dd['fixed4k_unique'], dd['cdc_unique']], [HI, MID, MID, 200])

# 2. compression: per-file z3, z19, z3+dict, solid z3, solid z19, solid z19 long, xz -9 (unique files)
c = D['compression']
bars('compress', [c['unique_raw'], c['per_file_z3'], c['per_file_z19'], c['per_file_z3_dict'], c['solid_uniq_z3'], c['solid_uniq_z19'], c['solid_uniq_z19long'], c['solid_uniq_xz9']],
     [HI, MID, MID, MID, 200, 200, 230, 110])

# 3. filters: false-positive rate vs bits per key, log scale
im, d = new(); axes(d)
def fx(b): return L + (R - L) * (b - 6) / (22 - 6)
def fy(p): return B - (B - T) * (math.log10(p) + 5.2) / (5.2 - 1)  # 1e-5.2 .. 1e-1
pts = [(fx(b / 10), fy((1 - math.exp(-max(1, round(b / 10 * math.log(2))) / (b / 10))) ** max(1, round(b / 10 * math.log(2))))) for b in range(60, 221)]
d.line(pts, fill=DIM, width=2)
for r in D['filters']['bloom']:
    x = fx(r['bpk']); d.ellipse([x - 6, fy(r['bloom']) - 6, x + 6, fy(r['bloom']) + 6], fill=HI)
    d.rectangle([x - 5, fy(r['blocked512']) - 5, x + 5, fy(r['blocked512']) + 5], outline=MID, width=2)
for k, r in D['filters']['xor'].items():
    x, y = fx(r['bpk']), fy(r['fpr']); d.polygon([(x, y - 9), (x - 8, y + 6), (x + 8, y + 6)], fill=200)
# information-theoretic floor: log2(1/eps) bits per key
d.line([(fx(-math.log2(p)), fy(p)) for p in [10 ** (-e / 20) for e in range(20, 105)] if 6 <= -math.log2(p) <= 22], fill=AX, width=1)
im.save(f'{OUT}/filters.png')

# 4. growth of distinct n-grams with corpus size (log-log)
im, d = new(); axes(d)
def gx(s): return L + (R - L) * (math.log10(s) - 6) / (7.7 - 6)
def gy(n): return B - (B - T) * (math.log10(n) - 4.3) / (6.9 - 4.3)
for row, sh in zip(D['heaps'], [DIM, MID, 200, HI]):
    p = [(gx(s), gy(n)) for s, n in row['points']]
    d.line(p, fill=sh, width=3)
    for x, y in p: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=sh)
# reference slope 1 (one new n-gram per byte would be linear)
d.line([(gx(1e6), gy(2e5)), (gx(10 ** 7.7), gy(2e5 * 10 ** 1.7))], fill=AX, width=1)
im.save(f'{OUT}/heaps.png')

# 5. shard routing: shards kept by exact n-gram check vs shards that hold an answer
im, d = new(); axes(d)
V = D['routing']['variants']; n = len(V); w = (R - L) / n; S = D['routing']['shards']
for i, v in enumerate(V):
    x0 = L + i * w + w * 0.2; x1 = L + (i + 1) * w - w * 0.2
    d.rectangle([x0, B - (B - T) * v['kept'] / S, x1, B - 1], fill=MID)
    d.rectangle([x0 + (x1 - x0) * 0.3, B - (B - T) * v['needed'] / S, x1 - (x1 - x0) * 0.3, B - 1], fill=HI)
im.save(f'{OUT}/routing.png')

# cover: a Bloom filter's bit array as a field, set bits bright, with a few probe paths falling through it
random.seed(71)
im = Image.new('L', (1440, 960), 0); d = ImageDraw.Draw(im)
cell = 12; cols, rows = 1440 // cell, 960 // cell
m = cols * rows; bits = [0] * m
for _ in range(int(m * 0.09)):
    h = random.random(); k = 5
    for i in range(k): bits[int((h * 1e9 + i * 7919 * h * 1e3)) % m] = 1
for idx, b in enumerate(bits):
    r, c2 = divmod(idx, cols)
    if b: d.rectangle([c2 * cell + 2, r * cell + 2, c2 * cell + cell - 3, r * cell + cell - 3], fill=random.randint(150, 255))
    elif random.random() < 0.25: d.rectangle([c2 * cell + 5, r * cell + 5, c2 * cell + 6, r * cell + 6], fill=45)
for _ in range(7):
    x, y = random.randint(0, 1440), 0
    pts = [(x, y)]
    while y < 960: x += random.randint(-40, 40); y += random.randint(60, 140); pts.append((x, y))
    d.line(pts, fill=120, width=2)
im = im.filter(ImageFilter.GaussianBlur(0.6)).resize((W, H), Image.LANCZOS)
im.save(f'{OUT}/cover.png')
print('ok')
