# Figures for article 5.04: python3 scripts/art64.py issues/5/articles/04/images
# Greyscale, no text. Data from scripts/demo64_out.json (scripts/demo64.py); the cover is an original composition.
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo64_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(c=BG): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: six photocopy generations of one halftone page. Each generation is the previous one, slightly
# shifted, blurred, thresholded and given toner noise, so the dot screen coarsens into blotches.
random.seed(64)
page = Image.new('L', (100, 150), 235); pd = ImageDraw.Draw(page)
for y in range(8, 150, 6):
    for x in range(6, 100, 6):
        r = 2.6 * (0.5 + 0.5 * math.sin(x / 13 + y / 19) * math.cos(y / 23))
        pd.ellipse([x - r, y - r, x + r, y + r], fill=20)
pd.rectangle([8, 10, 92, 34], fill=235)
for i, yy in enumerate(range(12, 34, 5)): pd.rectangle([10, yy, 10 + [80, 64, 72, 40, 56][i], yy + 2], fill=30)
gens = [page]
for g in range(5):
    p = gens[-1].rotate(random.uniform(-1.5, 1.5), fillcolor=235, translate=(random.randint(-1, 1), random.randint(-1, 1)))
    p = p.filter(ImageFilter.GaussianBlur(0.7 + 0.25 * g))
    p = p.point(lambda v, t=128 + 6 * g: 20 if v < t else 235)
    nd = ImageDraw.Draw(p)
    for _ in range(40 + 40 * g):
        x, y = random.randint(0, 99), random.randint(0, 149); nd.point((x, y), fill=random.choice([20, 235]))
    gens.append(p)
im, d = new(14)
for i, p in enumerate(gens):
    x = 22 + i * 114; y = 60 + (i % 2) * 18
    im.paste(p.resize((100, 150)), (x, y))
    im.paste(p.resize((100, 150)).transpose(Image.FLIP_TOP_BOTTOM).point(lambda v: v // 5), (x, y + 158))
im.save(f'{OUT}/cover.png')

# Timeline: active years of the cyberculture publications in the anarchivism.org index (and wholeearth.info),
# sorted by first year. Bars are active years; a short dim cap marks an open end ("?" in the source).
pubs = [p for p in D['anarchivism'] if p.get('start') and p['page'] != 'Electric_Word']
pubs.sort(key=lambda p: (p['start'], p['end'] or p['start']))
im, d = new()
x0, x1, y0 = 40, W - 30, 30; Y0, Y1 = 1968, 2012
def X(y): return x0 + (x1 - x0) * (y - Y0) / (Y1 - Y0)
for dec in range(1970, 2011, 10):
    d.line([X(dec), y0 - 8, X(dec), H - 20], fill=40)
for yr in (1984, 1993):
    d.line([X(yr), y0 - 8, X(yr), H - 20], fill=DIM)
step = (H - 60) / len(pubs)
for i, p in enumerate(pubs):
    y = y0 + i * step
    e = p['end'] if p['end'] and p['end'] < 2026 else None
    if e:
        d.rectangle([X(p['start']), y, X(e + 1), y + step * 0.6], fill=HI if p.get('scans') else MID)
    else:
        d.rectangle([X(p['start']), y, X(p['start'] + 1), y + step * 0.6], fill=HI if p.get('scans') else MID)
        d.rectangle([X(p['start'] + 1), y + step * 0.2, X(min(Y1, p['start'] + 4)), y + step * 0.4], fill=DIM)
im.save(f'{OUT}/timeline.png')

# Cheap Truth: words per issue (dim bars) and mentions of "cyberpunk" (bright squares, one per mention).
ct = D['cheap_truth']
im, d = new()
bx0, by1 = 50, H - 40; mx = max(r['words'] for r in ct); bw = (W - 100) / len(ct)
d.line([bx0 - 8, by1, W - 40, by1], fill=AX)
for i, r in enumerate(ct):
    x = bx0 + i * bw
    h = (by1 - 130) * r['words'] / mx
    d.rectangle([x + 4, by1 - h, x + bw - 6, by1], fill=DIM)
    for k in range(r['cyberpunk']):
        yy = by1 - h - 14 - k * 14
        d.rectangle([x + bw / 2 - 5, yy, x + bw / 2 + 5, yy + 10], fill=HI)
    if r['humanist']:
        d.rectangle([x + bw / 2 - 3, by1 + 8, x + bw / 2 + 3, by1 + 14], fill=MID)
im.save(f'{OUT}/cheaptruth.png')

# Afterlife: total Internet Archive downloads of the scans linked from anarchivism.org, by title (log scale).
rows = sorted([p for p in D['anarchivism'] if p.get('downloads')], key=lambda p: -p['downloads'])
im, d = new()
lx0, lx1, ly0 = 60, W - 40, 30; mx = math.log10(max(p['downloads'] for p in rows))
rs = (H - 60) / len(rows)
for k in range(2, int(mx) + 1):
    xx = lx0 + (lx1 - lx0) * k / mx; d.line([xx, ly0 - 8, xx, H - 20], fill=40)
for i, p in enumerate(rows):
    y = ly0 + i * rs
    d.rectangle([lx0, y, lx0 + (lx1 - lx0) * math.log10(p['downloads']) / mx, y + rs * 0.62], fill=HI if i < 3 else MID)
im.save(f'{OUT}/afterlife.png')
print('timeline order:', ' / '.join(f"{p['title']} {p['start']}" for p in pubs))
print('afterlife order:', ' / '.join(f"{p['title']} {p['downloads']}" for p in rows))
