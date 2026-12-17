# Figures for article 5.08: python3 scripts/art68.py issues/5/articles/08/images
# Grayscale, no text (captions carry the labels). Data from scripts/demo68_out.json (scripts/demo68.py).
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo68_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: a rank-size plot drawn as a field of squares. Each column is a company, ranked by size; the first few
# columns are tall (the headline companies), then a long, low, ragged tail runs to the right edge.
random.seed(68)
im, d = new(6)
n = 240; x0, x1, base = 24, W - 24, H - 40
for i in range(n):
    h = (H - 90) * (1 / (1 + 0.35 * i)) ** 0.75 + random.uniform(4, 22)
    x = x0 + (x1 - x0) * i / n
    v = 235 if i < 4 else 120 + random.randint(-30, 40)
    for y in range(int(base - h), base, 6):
        d.rectangle([x, y, x + (x1 - x0) / n - 1.2, y + 3], fill=v)
im.save(f'{OUT}/cover.png')

S = D['series']; years = [str(y) for y in D['years']]
X = lambda i: 40 + (W - 70) * i / (len(years) - 1)
def Y(v, top=20, bot=H - 30): return bot - (bot - top) * v

# Industry mix by batch year: stacked bands, bottom to top B2B, Healthcare, Fintech, Industrials, Consumer, other.
im, d = new()
keys = ['B2B', 'Healthcare', 'Fintech', 'Industrials', 'Consumer']
shades = [235, 175, 120, 205, 85, 45]
cum = [0.0] * len(years)
for k, sh in zip(keys + ['other'], shades):
    lo = cum[:]
    for i, y in enumerate(years):
        v = S[y]['industry'].get(k, 0) if k != 'other' else 1 - sum(S[y]['industry'].get(q, 0) for q in keys)
        cum[i] += v
    poly = [(X(i), Y(cum[i])) for i in range(len(years))] + [(X(i), Y(lo[i])) for i in reversed(range(len(years)))]
    d.polygon(poly, fill=sh)
for i in range(len(years)): d.line([X(i), H - 30, X(i), H - 24], fill=150)
im.save(f'{OUT}/mix.png')

# Three lines by batch year: share mentioning AI (brightest, thick), share in the San Francisco Bay Area (mid),
# share outside the United States (dim). Gridlines at 25, 50 and 75 percent.
im, d = new()
for g in (0.25, 0.5, 0.75): d.line([40, Y(g), W - 30, Y(g)], fill=40)
for key, sh, wd in (('non_us', 110, 3), ('bay', 175, 3), ('ai', 250, 5)):
    d.line([(X(i), Y(S[y][key])) for i, y in enumerate(years)], fill=sh, width=wd)
for i in range(len(years)): d.line([X(i), H - 30, X(i), H - 24], fill=150)
im.save(f'{OUT}/shift.png')

# Status by batch year: for each year a bar; bottom segment inactive (dim), then acquired (mid), then active and
# public (bright), each as a share of the year's companies.
im, d = new()
bw = (W - 70) / len(years) * 0.7
for i, y in enumerate(years):
    st = S[y]['status']; x = X(i) - bw / 2
    a = st.get('Inactive', 0); b = a + st.get('Acquired', 0)
    d.rectangle([x, Y(a), x + bw, Y(0)], fill=70)
    d.rectangle([x, Y(b), x + bw, Y(a)], fill=150)
    d.rectangle([x, Y(1), x + bw, Y(b)], fill=235)
im.save(f'{OUT}/status.png')

# Team sizes of active companies from 2015-2022 batches: one bar per size band (1-10, 11-25, 26-50, 51-100,
# 101-250, 251-1000, over 1000), height proportional to the count.
im, d = new()
th = D['team_hist']; mx = max(b['n'] for b in th)
bw = (W - 80) / len(th)
for i, b in enumerate(th):
    x = 40 + i * bw; h = (H - 70) * b['n'] / mx
    d.rectangle([x + 8, H - 30 - h, x + bw - 8, H - 30], fill=220 - i * 18)
im.save(f'{OUT}/teams.png')

# The article's map: regions (rows, by number of companies) by parts of the article (columns); each disc's area
# is proportional to the number of companies in that cell.
im, d = new()
mat = D['matrix']; R_, C_ = len(mat), len(mat[0]); mxc = max(max(r) for r in mat)
cw = (W - 60) / C_; rh = (H - 40) / R_
for r in range(R_):
    for c in range(C_):
        v = mat[r][c]; cx = 30 + cw * (c + 0.5); cy = 20 + rh * (r + 0.5)
        d.ellipse([cx - 1.5, cy - 1.5, cx + 1.5, cy + 1.5], fill=60)
        if v:
            rad = min(cw, rh) * 0.48 * math.sqrt(v / mxc)
            d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=235)
im.save(f'{OUT}/map.png')
print('ok')
