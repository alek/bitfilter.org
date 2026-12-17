# Figures for article 3.10: python3 scripts/art46.py issues/3/articles/10/images
# Greyscale, no text. Data from scripts/demo46_out.json (Python 3.9 standard library, measured).
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo46_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)

def squarify(items, x, y, w, h):
    """Squarified treemap (Bruls, Huizing, van Wijk 2000). items: list of (value, payload), sorted desc."""
    out = []; items = [it for it in items if it[0] > 0]
    total = sum(v for v, _ in items)
    if not items or w <= 0 or h <= 0: return out
    scale = w * h / total; items = [(v * scale, p) for v, p in items]
    def worst(row, side):
        s = sum(v for v, _ in row); mx = max(v for v, _ in row); mn = min(v for v, _ in row)
        return max(side * side * mx / (s * s), s * s / (side * side * mn))
    while items:
        side = min(w, h); row = [items[0]]; i = 1
        while i < len(items) and worst(row + [items[i]], side) <= worst(row, side): row.append(items[i]); i += 1
        items = items[i:]; s = sum(v for v, _ in row)
        if w >= h:
            cw = s / h; cy = y
            for v, p in row: ch = v / cw; out.append((x, cy, cw, ch, p)); cy += ch
            x += cw; w -= cw
        else:
            rh = s / w; cx = x
            for v, p in row: cw2 = v / rh; out.append((cx, y, cw2, rh, p)); cx += cw2
            y += rh; h -= rh
    return out

# Cover: a treemap of the standard-library slice, shaded by mean cyclomatic complexity.
def treemap(path, w, h, pad):
    im = Image.new('L', (w, h), BG); d = ImageDraw.Draw(im)
    T = D['tree']; pk = sorted(((sum(m['loc'] for m in v.values()), k) for k, v in T.items()), reverse=True)
    for x, y, cw, ch, p in squarify(pk, pad, pad, w - 2 * pad, h - 2 * pad):
        d.rectangle([x, y, x + cw, y + ch], outline=AX, width=3)
        mods = sorted(((m['loc'], m['cc']) for m in T[p].values()), reverse=True)
        for x2, y2, c2, h2, cc in squarify(mods, x + 4, y + 4, cw - 8, ch - 8):
            g = int(min(245, 60 + (cc - 1) * 45))
            if c2 < 3 or h2 < 3: continue
            d.rectangle([x2 + 1, y2 + 1, x2 + c2 - 1, y2 + h2 - 1], fill=g)
    im.save(path)
# Cover: a SeeSoft-style view of four standard-library modules: one thin bar per line, length = line length,
# brightness = indentation depth.
im, d = new(); LIBD = os.path.dirname(os.__file__)
files = ['email/feedparser.py', 'json/decoder.py', 'asyncio/base_events.py', 'html/parser.py']
for c, f in enumerate(files):
    lines = open(os.path.join(LIBD, f)).read().splitlines()
    step = max(1, len(lines) // 440)
    for k, l in enumerate(lines[::step][:440]):
        ind = (len(l) - len(l.lstrip(' '))) // 4; ln = len(l.strip())
        if not ln: continue
        x0 = 20 + c * 175; d.line([(x0 + ind * 6, 20 + k), (x0 + min(160, ind * 6 + ln * 1.6), 20 + k)], fill=min(245, 90 + ind * 40), width=1)
im.save(f'{OUT}/cover.png')
treemap(f'{OUT}/treemap.png', W, H, 10)

# Spearman correlation matrix of six metrics (bright = high).
im, d = new(); R = D['spearman']; n = len(R); s = 64; x0 = (W - n * s) // 2; y0 = (H - n * s) // 2
for i in range(n):
    for j in range(n):
        g = int(30 + max(0, R[i][j]) * 215); d.rectangle([x0 + j * s + 2, y0 + i * s + 2, x0 + (j + 1) * s - 2, y0 + (i + 1) * s - 2], fill=g)
im.save(f'{OUT}/metrics.png')

# Dependency structure matrix for asyncio: a dot where row module imports column module.
im, d = new(); M = D['dsm']; n = len(M['modules']); s = min((H - 40) // n, 15); x0 = (W - n * s) // 2; y0 = (H - n * s) // 2
d.rectangle([x0, y0, x0 + n * s, y0 + n * s], outline=AX, width=2)
for k in range(n): d.rectangle([x0 + k * s + 3, y0 + k * s + 3, x0 + (k + 1) * s - 3, y0 + (k + 1) * s - 3], fill=DIM)
for i, j in M['edges']: d.rectangle([x0 + j * s + 2, y0 + i * s + 2, x0 + (j + 1) * s - 2, y0 + (i + 1) * s - 2], fill=HI)
im.save(f'{OUT}/dsm.png')

# Trace size: source tokens (dim) vs full-trace tokens (bright) per program, log scale.
im, d = new(); d.line([(60, 430), (690, 430)], fill=AX, width=4); d.line([(60, 430), (60, 40)], fill=AX, width=4)
TR = list(D['traces'].values()); fy = lambda v: 430 - math.log10(max(v, 1)) / 5 * 380
for e in range(1, 5): y = fy(10 ** e); d.line([(50, y), (60, y)], fill=AX, width=3)
for i, t in enumerate(TR):
    x = 110 + i * 150; d.rectangle([x, fy(t['src_tokens']), x + 50, 430], fill=MID); d.rectangle([x + 56, fy(t['trace_tokens']), x + 106, 430], fill=HI)
im.save(f'{OUT}/traces.png')
print('ok')
