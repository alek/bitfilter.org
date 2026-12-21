# Figures for article 6.04: python3 scripts/art76.py issues/6/articles/04/images
# Grayscale, no text. Data from scripts/demo76_out.json (scripts/demo76.py); the cover is an original composition
# (no book-cover art is used).
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo76_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)
x0, x1, y0, y1 = 60, W - 40, H - 50, 40

# Cover: a rhizome. Many thin lines branch and reconnect from scattered seeds; one small bright knot where several
# meet, and a hollow ring (a mouth) that a few lines run into and stop.
random.seed(604)
im, d = new(5)
seeds = [(random.uniform(30, W - 30), random.uniform(30, H - 30)) for _ in range(70)]
for _ in range(420):
    a, b = random.sample(seeds, 2)
    if math.dist(a, b) > 190: continue
    mx, my = (a[0] + b[0]) / 2 + random.uniform(-30, 30), (a[1] + b[1]) / 2 + random.uniform(-30, 30)
    pts = [(a[0] + (mx - a[0]) * t / 10, a[1] + (my - a[1]) * t / 10) for t in range(11)] + \
          [(mx + (b[0] - mx) * t / 10, my + (b[1] - my) * t / 10) for t in range(1, 11)]
    d.line(pts, fill=random.choice([110, 140, 170]), width=1)
for s in seeds:
    d.ellipse([s[0] - 3, s[1] - 3, s[0] + 3, s[1] + 3], fill=200)
kx, ky = 470, 205
for s in sorted(seeds, key=lambda s: math.dist(s, (kx, ky)))[:9]:
    d.line([s, (kx, ky)], fill=210, width=2)
d.ellipse([kx - 7, ky - 7, kx + 7, ky + 7], fill=250)
cx, cy, r = 220, 300, 58
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=230, width=3)
d.ellipse([cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12], fill=0)
for k in range(6):
    ang = k * math.pi / 3 + 0.3
    d.line([(cx + 140 * math.cos(ang), cy + 140 * math.sin(ang)), (cx + (r + 2) * math.cos(ang), cy + (r + 2) * math.sin(ang))], fill=200, width=2)
im = im.filter(ImageFilter.GaussianBlur(0.35)); im.save(f'{OUT}/cover.png')

# Lineage: thinker and concept articles on an inner circle ordered by PageRank (brightness and size), their
# Wikipedia links as faint chords; the eighteen books on an outer ring, joined to the thinkers their public
# descriptions name (bright lines).
G = D['graph']; nodes = G['nodes']; pr = dict(G['pagerank'])
order = sorted(nodes, key=lambda p: -pr[p])
im, d = new()
cx, cy = W / 2, H / 2 + 4; R1, R2 = 150, 222
pos = {}
for i, p in enumerate(order):
    a = 2 * math.pi * i / len(order) - math.pi / 2
    pos[p] = (cx + R1 * math.cos(a), cy + R1 * 0.92 * math.sin(a))
for a_, b_ in G['edges']:
    d.line([pos[a_], pos[b_]], fill=26)
NAME2PAGE = {'Deleuze': 'Gilles Deleuze', 'Guattari': 'Félix Guattari', 'Baudrillard': 'Jean Baudrillard', 'Fisher': 'Mark Fisher',
             'Land': 'Nick Land', 'Lacan': 'Jacques Lacan', 'Freud': 'Sigmund Freud', 'Stiegler': 'Bernard Stiegler',
             'Simondon': 'Gilbert Simondon', 'Yuk Hui': 'Yuk Hui', 'Heidegger': 'Martin Heidegger', 'Descola': 'Philippe Descola',
             'Viveiros de Castro': 'Eduardo Viveiros de Castro', 'Laruelle': 'François Laruelle', 'Marx': 'Karl Marx',
             'Žižek': 'Slavoj Žižek', 'Jameson': 'Fredric Jameson', 'Berardi': 'Franco Berardi', 'Preciado': 'Paul B. Preciado',
             'Bataille': 'Georges Bataille', 'Ballard': 'J. G. Ballard', 'Kant': 'Immanuel Kant', 'Ferenczi': 'Sándor Ferenczi',
             'Lamarre': 'Thomas Lamarre', 'Karatani': 'Kojin Karatani'}
books = D['catalog']
bpos = []
for i, b in enumerate(books):
    a = 2 * math.pi * (i + 0.5) / len(books) - math.pi / 2
    bpos.append((cx + R2 * 1.32 * math.cos(a), cy + R2 * 0.9 * math.sin(a)))
for (bx, by), b in zip(bpos, books):
    for p in b['curated']:
        if p in pos: d.line([(bx, by), pos[p]], fill=150, width=1)
for p in order:
    s = 2 + 90 * pr[p]; v = int(90 + 3800 * pr[p]); v = min(v, 250)
    x, y = pos[p]; d.ellipse([x - s, y - s, x + s, y + s], fill=v)
for (bx, by), b in zip(bpos, books):
    d.rectangle([bx - 6, by - 9, bx + 6, by + 9], outline=235, width=2)
im.save(f'{OUT}/lineage.png')

# Catalog: one column per year 2023-2026, one cell per book, brightness by theme group.
THEMES = ['press manifesto', 'body & capital', 'AI & art', 'AI & power', 'online avant-garde', 'simulation & the end',
          'desire & media', 'capital as agent', 'cosmotechnics & space']
im, d = new()
years = [2023, 2024, 2025, 2026]; cw = 130; gx = (W - cw * 4) // 2
for j, y in enumerate(years):
    bs = [b for b in books if b['year'] == y]
    for k, b in enumerate(bs):
        x, yy = gx + j * cw, y0 - (k + 1) * 58
        v = 60 + 190 * THEMES.index(b['theme']) // (len(THEMES) - 1)
        d.rectangle([x + 10, yy + 4, x + cw - 10, yy + 54], fill=v, outline=245 if b['named'] else 90, width=2)
d.line([gx, y0 + 6, gx + 4 * cw, y0 + 6], fill=150)
im.save(f'{OUT}/catalog.png')

# Attention: monthly English Wikipedia page views, 2016-01 to 2026-11, each series scaled to its own maximum
# (shape, not size). Four series: Accelerationism (bright), Hauntology, Capitalist Realism, Corecore (dim).
im, d = new(); d.line([x0, y0, x1, y0], fill=150); d.line([x0, y0, x0, y1], fill=150)
months = [f'{y}{m:02d}' for y in range(2016, 2027) for m in range(1, 13) if f'{y}{m:02d}' <= '202611']
lx = lambda i: x0 + i / (len(months) - 1) * (x1 - x0)
for yr in range(2017, 2027):
    i = months.index(f'{yr}01'); d.line([lx(i), y0, lx(i), y1], fill=30)
for name, shade, wd in [('Corecore', 80, 1), ('Capitalist_Realism', 130, 2), ('Hauntology', 180, 2), ('Accelerationism', 250, 3)]:
    s = D['views_monthly'][name]; vals = [s.get(m, 0) for m in months]
    # 3-month moving average to keep the shape readable
    sm = [sum(vals[max(0, i - 1):i + 2]) / len(vals[max(0, i - 1):i + 2]) for i in range(len(vals))]
    mx = max(sm) or 1
    d.line([(lx(i), y0 - v / mx * (y0 - y1)) for i, v in enumerate(sm)], fill=shade, width=wd)
im.save(f'{OUT}/attention.png')
print('figures written to', OUT)
