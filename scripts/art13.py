# Figures for article 13 (Lean theorem proving since 2025): python3 scripts/art13.py issues/13/images
# Data charts read scripts/lean_*.json when present.
import json, os, sys, datetime, random
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
HERE = os.path.dirname(__file__)
J = lambda n: json.load(open(os.path.join(HERE, n))) if os.path.exists(os.path.join(HERE, n)) else None

def dashed(d, y, x0, x1, c=DIM):
    for xx in range(int(x0), int(x1), 10): d.line([(xx, y), (xx + 3, y)], fill=c)

# Cover: a proof search tree growing downward; most branches die, one path reaches the bottom.
random.seed(13)
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
def grow(x, y, depth, live):
    if depth == 5:
        if live: d.rectangle([x - 14, y - 14, x + 14, y + 14], fill=HI)
        return
    kids = random.choice([2, 3])
    pick = random.randrange(kids) if live else -1
    span = 250 / (2.05 ** depth)
    for k in range(kids):
        nx = x + (k - (kids - 1) / 2) * span; ny = y + 84
        on = k == pick
        if not on and random.random() < .35 and depth > 1:
            d.line([(x, y), (nx, ny - 30)], fill=MID, width=4); d.ellipse([nx - 6, ny - 36, nx + 6, ny - 24], outline=MID, width=3); continue
        d.line([(x, y), (nx, ny)], fill=HI if on else MID, width=10 if on else 4)
        grow(nx, ny, depth + 1, on)
    d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=HI if live else MID)
grow(360, 34, 0, True)
im.save(f'{OUT}/cover.png')

# Trust: a large untrusted region (search, tactics, AI) produces a proof term; a small kernel checks it,
# with independent checkers beside it. The statement at the top is the one thing only a human can check.
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
d.rectangle([40, 30, 680, 80], outline=HI, width=3)                      # statement
for yy in range(42, 72, 8):
    for xx in range(54, 668, 8): d.point((xx, yy), fill=MID)
for yy in range(120, 330, 9):                                             # untrusted: dense dots
    for xx in range(60, 660, 9):
        if random.random() < .55: d.ellipse([xx - 1.6, yy - 1.6, xx + 1.6, yy + 1.6], fill=DIM + 30)
d.rectangle([40, 110, 680, 340], outline=DIM, width=2)
d.line([(360, 80), (360, 110)], fill=HI, width=3)
d.line([(360, 340), (360, 372)], fill=HI, width=4); d.polygon([(348, 368), (372, 368), (360, 384)], fill=HI)
d.rectangle([300, 388, 420, 450], fill=HI)                                # kernel
for cx in (180, 540):                                                     # independent checkers
    d.rectangle([cx - 50, 400, cx + 50, 440], outline=MID, width=3)
    for xx in range(min(cx, 360) + 54 if cx < 360 else 424, max(cx, 360) - 60 if cx > 360 else cx - 50 + 0, 10): pass
for xx in range(234, 296, 10): d.line([(xx, 420), (xx + 4, 420)], fill=MID, width=2)
for xx in range(424, 488, 10): d.line([(xx, 420), (xx + 4, 420)], fill=MID, width=2)
im.save(f'{OUT}/trust.png')

# Mathlib size: lines of code at the end of each month since the port from Lean 3 finished (Aug 2023).
G = J('lean_mathlib_growth.json')
if G:
    ks = sorted(k for k in G['lines'] if k >= '2023-08')
    im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
    top = 2_750_000
    X = lambda i: 80 + 610 * i / (len(ks) - 1); Y = lambda v: 430 - 390 * v / top
    d.line([(60, 430), (705, 430)], fill=AX, width=2); d.line([(60, 40), (60, 430)], fill=AX, width=2)
    for v in range(500_000, top, 500_000): dashed(d, Y(v), 60, 705)
    for i, k in enumerate(ks):
        if k.endswith('-01'): d.line([(X(i), 430), (X(i), 442)], fill=AX, width=2)
        if k.startswith('2025') or k.startswith('2026'): d.line([(X(i), 430), (X(i), Y(G['lines'][k]))], fill=DIM, width=3)
    pts = [(X(i), Y(G['lines'][k])) for i, k in enumerate(ks)]
    d.line(pts, fill=HI, width=5)
    for k in ('2025-01', '2026-11'):
        i = ks.index(k); x, y = pts[i]; d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=BG, outline=HI, width=4)
    im.save(f'{OUT}/mathlib.png')

# PutnamBench (Lean, with answers given): every leaderboard entry by date (rings) and the best so far (line).
P = J('lean_putnambench.json')
if P:
    rows = sorted((v['date-added'], n) for v in P.values() for t, n in v['num-solved'].items() if t == 'lean-wsolution')
    d0 = datetime.date(2024, 7, 1); d1 = datetime.date(2026, 10, 15)
    day = lambda s: (datetime.date.fromisoformat(s) - d0).days
    span = (d1 - d0).days
    im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
    X = lambda s: 70 + 630 * day(s) / span; Y = lambda v: 430 - 380 * v / 700
    d.line([(60, 430), (705, 430)], fill=AX, width=2); d.line([(60, 40), (60, 430)], fill=AX, width=2)
    dashed(d, Y(672), 60, 705, MID)
    for y in (2025, 2026): d.line([(X(f'{y}-01-01'), 430), (X(f'{y}-01-01'), 442)], fill=AX, width=2)
    best, line = 0, [(X(rows[0][0]), Y(0))]
    for s, n in rows:
        if n > best:
            line += [(X(s), Y(best)), (X(s), Y(n))]; best = n
    line.append((X('2026-10-05'), Y(best)))
    d.line(line, fill=HI, width=4)
    for s, n in rows:
        x, y = X(s), Y(n); d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=BG, outline=MID, width=2)
    im.save(f'{OUT}/putnam.png')

# Our test: problems closed by each built-in tactic alone, and by the prover model, on the 244 miniF2F test problems.
T = J('lean_tactics.json')
if T:
    Mo = J('lean_model.json') or {}
    bars = [{'n': v['n']} for k, v in sorted(T['tactics'].items(), key=lambda kv: -kv[1]['n'])] + [{'n': T['union'], 'kind': 'union'}]
    if Mo: bars += [{'n': Mo['pass1'], 'kind': 'model'}, {'n': Mo['passk'], 'kind': 'model'}, {'n': Mo['union_all'], 'kind': 'union'}]
    im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
    Y = lambda v: 430 - 390 * v / 244
    d.line([(40, 430), (705, 430)], fill=AX, width=2)
    dashed(d, Y(244), 40, 705, MID)
    bw = 600 / len(bars)
    for i, b in enumerate(bars):
        x = 60 + i * bw + bw * .2; kind = b.get('kind', 'tactic')
        if kind == 'tactic': d.rectangle([x, Y(b['n']), x + bw * .6, 430], fill=MID)
        elif kind == 'union': d.rectangle([x, Y(b['n']), x + bw * .6, 430], fill=HI)
        else:
            d.rectangle([x, Y(b['n']), x + bw * .6, 430], outline=HI, width=3)
            for yy in range(int(Y(b['n'])) + 8, 426, 8):
                for xx in range(int(x) + 6, int(x + bw * .6) - 3, 8): d.point((xx, yy), fill=HI)
    im.save(f'{OUT}/tactics.png')
print('done')
