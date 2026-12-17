# Figures for article 3.12: python3 scripts/art48.py issues/3/articles/12/images
# Greyscale, no text. Data from scripts/demo48_out.json (measured) and, for the cost figure, the published
# numbers quoted in the article (seL4 2009, Atmosphere 2025, MachCSL/xv6 2026).
import os, sys, math, json, collections
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo48_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(w=W, h=H): im = Image.new('L', (w, h), BG); return im, ImageDraw.Draw(im)

# Cover: every reachable state of the correct payment model, one row per BFS depth.
def graph(path, w, h, pad):
    im, d = new(w, h); G = D['graph']; dep = G['depth']; rows = collections.defaultdict(list)
    for i, k in enumerate(dep): rows[k].append(i)
    nr = max(dep) + 1; pos = {}
    for k, ids in rows.items():
        y = pad + k * (h - 2 * pad) / (nr - 1)
        for j, i in enumerate(ids): pos[i] = (pad + (j + 0.5) * (w - 2 * pad) / len(ids), y)
    for a, b in G['edges']:
        if a == b: continue
        d.line([pos[a], pos[b]], fill=DIM if dep[b] > dep[a] else 40, width=1)
    done = set(G['done'])
    for i, (x, y) in pos.items():
        r = 5 if i in done else 3; d.ellipse([x - r, y - r, x + r, y + r], fill=HI if i in done else MID)
    im.save(path)
graph(f'{OUT}/cover.png', W, H, 30)

# State-space growth: reachable states (log scale) for 1-4 concurrent orders; dim = 1 retry, bright = 2 retries.
im, d = new(); d.line([(60, 430), (690, 430)], fill=AX, width=4); d.line([(60, 430), (60, 40)], fill=AX, width=4)
fy = lambda v: 430 - math.log10(max(v, 1)) / 7 * 380
for e in range(1, 7): y = fy(10 ** e); d.line([(50, y), (60, y)], fill=AX, width=3)
for g in D['growth']:
    x = 90 + (g['orders'] - 1) * 150 + (0 if g['retries'] == 1 else 58)
    d.rectangle([x, fy(g['states']), x + 52, 430], fill=MID if g['retries'] == 1 else HI)
im.save(f'{OUT}/growth.png')

# Proof size relative to code size (log scale): seL4 2009 (200,000 lines of Isabelle / 7,500 lines of verified C),
# Atmosphere 2025 (20.1K lines of specification and proof / 6K lines of Rust), MachCSL 2026 (about 1.6 million lines
# of Rocq / 6,657 lines of C and assembly).
im, d = new(); d.line([(60, 430), (690, 430)], fill=AX, width=4); d.line([(60, 430), (60, 40)], fill=AX, width=4)
fy = lambda v: 430 - math.log10(v) / 3 * 380
for e in (1, 10, 100, 1000): y = fy(e); d.line([(50, y), (60, y)], fill=AX, width=3)
for i, (r, g) in enumerate(((200000 / 7500, MID), (20100 / 6000, DIM + 40), (1.6e6 / 6657, HI))):
    x = 130 + i * 190; d.rectangle([x, fy(r), x + 110, 430], fill=g)
im.save(f'{OUT}/cost.png')
print('ok')
