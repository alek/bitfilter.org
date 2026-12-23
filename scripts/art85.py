# Figures for article 6.12: python3 scripts/art85.py issues/6/articles/12/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo85_out.json.
import os, sys, json, random, math
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo85_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: a long shelf of book spines seen edge-on. Each spine is one book named in the thread; its height follows
# the length of its title, its width the number of people who named it, its gray its category. Spines lean when
# they run out of support at the end of a run; one bright spine stands for the most-named book.
random.seed(612)
im, d = new(6)
R = D['ranked']; tone = {'lit': 150, 'sf': 120, 'fan': 95, 'gen': 75, 'hist': 175, 'pol': 200, 'tech': 225, 'sci': 190, 'self': 110, 'phil': 135}
order = R[:]; random.shuffle(order)
shelves = [150, 310, 470]; x = 14; s = 0
for r in order:
    w = 4 + 3 * r['users'] + random.randint(0, 3)
    if x + w > W - 14:
        s += 1; x = 14
        if s >= len(shelves): break
    base = shelves[s]; h = 60 + min(80, len(r['title']) * 2) + random.randint(-8, 8)
    g = 250 if r is R[0] else min(200, tone.get(r['cat'], 120) + random.randint(-18, 18))
    d.rectangle([x, base - h, x + w - 1, base], fill=g)
    if w > 9: d.line([(x + 2, base - h + 10), (x + w - 3, base - h + 10)], fill=max(0, g - 60), width=1)
    x += w + 1
for b in shelves: d.rectangle([0, b + 1, W, b + 6], fill=60)
im.save(f'{OUT}/cover.png')

# Most-named books: one bar per book (top 30), length = distinct people naming it, the bright inner part = people
# who named it in a top-level comment rather than a reply.
im, d = new()
top = R[:30]; m = max(r['users'] for r in top); bh = (H - 20) / len(top)
for i, r in enumerate(top):
    y = 10 + i * bh; L = (W - 40) * r['users'] / m; Lt = (W - 40) * r['top_users'] / m
    d.rectangle([20, y + 2, 20 + L, y + bh - 3], fill=90 if r['kind'] == 'F' else 140)
    d.rectangle([20, y + 2, 20 + Lt, y + bh - 3], fill=235)
im.save(f'{OUT}/ranked.png')

# Categories: one bar per category, length = share of (person, book) recommendations; fiction above, nonfiction below.
im, d = new()
cats = D['shares']['cat']; F = ['lit', 'sf', 'fan', 'gen']; N = ['hist', 'pol', 'tech', 'self', 'sci', 'phil']
mx = max(v[1] for v in cats.values()); bh = (H - 40) / 11
for i, k in enumerate(F + [None] + N):
    if k is None: continue
    y = 15 + i * bh; v = cats.get(k, [0, 0])[1]
    d.rectangle([20, y + 3, 20 + (W - 40) * v / mx, y + bh - 4], fill=210 if k in F else 120)
im.save(f'{OUT}/cats.png')

# Publication years: one column per decade from 1900 (counts of recommendations), plus a separate column at the far
# left for everything first published before 1900.
im, d = new()
dec = {int(k): v for k, v in D['years']['by_decade'].items()}; ks = list(range(1900, 2030, 10))
vals = [D['years']['pre1900']] + [dec.get(k, 0) for k in ks]; mx = max(vals); cw = (W - 40) / len(vals)
for i, v in enumerate(vals):
    x = 20 + i * cw; h = (H - 40) * v / mx
    d.rectangle([x + 4, H - 20 - h, x + cw - 4, H - 20], fill=110 if i == 0 else (240 if ks[i - 1] >= 2020 else 170))
d.line([(20 + cw, 20), (20 + cw, H - 20)], fill=60, width=1)
im.save(f'{OUT}/years.png')

# Perennials: rows = the 30 most-named books of 2026, columns = nine earlier threads then 2026; cell brightness =
# number of people naming the book in that thread (square-root scale).
im, d = new()
P = D['persist'][:30]; ys = list(P[0]['by_year'].keys())
cols = ys + ['2026']; cw = (W - 40) / len(cols); rh = (H - 20) / len(P)
mx = max(max(max(p['by_year'].values()), p['users_2026']) for p in P)
for i, p in enumerate(P):
    for j, y in enumerate(cols):
        v = p['users_2026'] if y == '2026' else p['by_year'][y]
        g = 18 if v == 0 else int(70 + 185 * math.sqrt(v / mx))
        d.rectangle([20 + j * cw + 2, 10 + i * rh + 1, 20 + (j + 1) * cw - 2, 10 + (i + 1) * rh - 1], fill=g)
d.line([(20 + (len(cols) - 1) * cw, 6), (20 + (len(cols) - 1) * cw, H - 6)], fill=255, width=1)
im.save(f'{OUT}/perennial.png')

# Author gender and original language: two stacked horizontal bars (gender: men, women, unknown; language: English,
# then all others), as shares of recommendations.
im, d = new()
g = D['shares']['gender']; l = D['shares']['lang']
def bar(y, parts):
    x = 20
    for v, c in parts:
        w = (W - 40) * v; d.rectangle([x, y, x + w, y + 120], fill=c); x += w
bar(80, [(g.get('m', [0, 0])[1], 120), (g.get('f', [0, 0])[1], 235), (g.get('x', [0, 0])[1], 50)])
others = 1 - l.get('en', [0, 0])[1]
bar(280, [(l.get('en', [0, 0])[1], 120), (others, 235)])
im.save(f'{OUT}/who.png')
print('figures written to', OUT)
