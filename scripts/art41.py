# Figures for article 3.05: python3 scripts/art41.py issues/3/articles/05/images
# Greyscale, no text. Data from scripts/demo41_out.json.
import os, sys, math, json, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo41_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def frame(d): d.line([(60, 430), (690, 430)], fill=AX, width=4); d.line([(60, 430), (60, 40)], fill=AX, width=4)
def hgrid(d, ys):
    for y in ys: d.line([(50, y), (60, y)], fill=AX, width=3); dashed(d, (65, y), (690, y), 40, 12, 1)

# Cover: scattered, irregular fragments on the left are sorted into an aligned grid on the right.
im, d = new(); R = random.Random(5)
for k in range(60):
    x, y = R.randint(30, 300), R.randint(40, 440); w, h = R.randint(14, 60), R.randint(6, 18)
    d.rectangle([x, y, x + w, y + h], fill=[DIM, MID, HI][k % 3])
for r in range(12):
    for c in range(5):
        x, y = 420 + c * 56, 50 + r * 33; d.rectangle([x, y, x + 44, y + 20], fill=[DIM, MID, HI][(r + c) % 3])
for y in range(60, 430, 24): dashed(d, (320, y), (400, y), DIM, 8, 2)
im.save(f'{OUT}/cover.png')

# Fellegi-Sunter match weights: histograms (log counts) for true matches (bright) and non-matches (mid), -20..20.
im, d = new(); frame(d)
lk = D['linkage']; nb = len(lk['weights_match']); bw = 630 / nb
fy = lambda c: 430 - (math.log10(c + 1) / 5) * 380
hgrid(d, [fy(10 ** k) for k in (1, 2, 3, 4)])
for i in range(nb):
    x = 62 + i * bw
    d.rectangle([x + 2, fy(lk['weights_non'][i]), x + bw / 2, 430], fill=MID)
    d.rectangle([x + bw / 2, fy(lk['weights_match'][i]), x + bw - 2, 430], fill=HI)
dashed(d, (62 + nb / 2 * bw, 40), (62 + nb / 2 * bw, 430), AX, 10, 2)
im.save(f'{OUT}/weights.png')

# Blocking: candidate pairs (log, mid bars) and recall (bright dots), for all pairs, ZIP, name prefix, union.
im, d = new(); frame(d)
B = D['blocking']; keys = ['all pairs', 'ZIP code', 'first 3 letters of normalized name', 'name prefix OR ZIP (union)']
fy = lambda p: 430 - math.log10(p) / 7 * 380; fr = lambda r: 430 - r * 380
hgrid(d, [fr(r) for r in (0.25, 0.5, 0.75, 1.0)])
for i, k in enumerate(keys):
    x = 110 + i * 150
    d.rectangle([x, fy(B[k]['pairs']), x + 70, 430], fill=MID)
    yy = fr(B[k]['recall']); d.ellipse([x + 25, yy - 10, x + 45, yy + 10], fill=HI)
im.save(f'{OUT}/blocking.png')

# Linking accuracy: exact, normalized exact, character n-grams (bars, 0..1).
im, d = new(); frame(d)
M = D['linking']['methods']; ks = ['exact string match', 'normalized exact match', 'character n-gram nearest synonym']
fr = lambda r: 430 - r * 380; hgrid(d, [fr(r) for r in (0.25, 0.5, 0.75, 1.0)])
for i, k in enumerate(ks):
    x = 140 + i * 170; d.rectangle([x, fr(M[k]['acc']), x + 100, 430], fill=HI if i == 2 else MID)
im.save(f'{OUT}/linking.png')

# Constrained decoding: model's own distribution over valid codes (bright) vs token-level masking (mid), A1, A2, B7.
im, d = new(); frame(d)
C = D['constrained']; fr = lambda r: 430 - r * 380 / 0.8; hgrid(d, [fr(r) for r in (0.2, 0.4, 0.6, 0.8)])
for i, s in enumerate(['A1', 'A2', 'B7']):
    x = 130 + i * 190
    d.rectangle([x, fr(C['target'][s]), x + 60, 430], fill=HI)
    d.rectangle([x + 70, fr(C['token_masking'][s]), x + 130, 430], fill=MID)
im.save(f'{OUT}/constrained.png')

# Weak supervision accuracy (on covered points): majority, label model; with and without duplicated LFs.
im, d = new(); frame(d)
Wk = D['weak']; vals = [Wk['majority']['accuracy'], Wk['label_model']['accuracy'], Wk['majority_without_copies']['accuracy'], Wk['label_model_without_copies']['accuracy']]
fr = lambda r: 430 - (r - 0.5) / 0.5 * 380; hgrid(d, [fr(r) for r in (0.6, 0.7, 0.8, 0.9, 1.0)])
for i, v in enumerate(vals):
    x = 100 + i * 150 + (30 if i >= 2 else 0); d.rectangle([x, fr(v), x + 90, 430], fill=[MID, DIM + 40, MID, HI][i])
im.save(f'{OUT}/weak.png')
print('ok', sorted(os.listdir(OUT)))
