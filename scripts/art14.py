# Figures for article 14 (Claude Code internals): python3 scripts/art14.py issues/14/images
# Data charts read scripts/cc_aidev.json (made by cc14_aidev.py).
import json, os, sys, math, random
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
HERE = os.path.dirname(__file__)
D = json.load(open(os.path.join(HERE, 'cc_aidev.json')))
new = lambda: (lambda im: (im, ImageDraw.Draw(im)))(Image.new('L', (W, H), BG))
def dashed(d, y, x0, x1, c=DIM):
    for xx in range(int(x0), int(x1), 10): d.line([(xx, y), (xx + 3, y)], fill=c)
def arc_arrow(d, cx, cy, r, a0, a1, c, w):
    pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 2)]
    d.line(pts, fill=c, width=w, joint='curve')
    a = math.radians(a1); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    tx, ty = -math.sin(a), math.cos(a); nx, ny = math.cos(a), math.sin(a); s = w * 2.2
    d.polygon([(x + tx * s * 1.4, y + ty * s * 1.4), (x + nx * s, y + ny * s), (x - nx * s, y - ny * s)], fill=c)

# Cover: a small bright loop at the centre, tools on spokes, inside a large field of harness.
random.seed(14)
im, d = new()
for yy in range(12, H - 8, 10):
    for xx in range(12, W - 8, 10):
        r = math.hypot(xx - 360, yy - 240)
        if r > 150 and random.random() < .5: d.ellipse([xx - 1.8, yy - 1.8, xx + 1.8, yy + 1.8], fill=DIM + 20)
d.ellipse([210, 90, 510, 390], outline=MID, width=3)
for k in range(8):
    a = math.radians(k * 45 + 22)
    x0, y0 = 360 + 92 * math.cos(a), 240 + 92 * math.sin(a); x1, y1 = 360 + 150 * math.cos(a), 240 + 150 * math.sin(a)
    d.line([(x0, y0), (x1, y1)], fill=MID, width=4); d.rectangle([x1 - 13, y1 - 13, x1 + 13, y1 + 13], fill=HI if k in (1, 5) else MID)
arc_arrow(d, 360, 240, 70, -60, 250, HI, 12)
d.ellipse([340, 220, 380, 260], fill=HI)
im.save(f'{OUT}/cover.png')

# Anatomy: the model call (centre), the loop, tools, then layers of harness: context management,
# permissions, sandbox. Drawn as nested rounded frames with the loop small in the middle.
im, d = new()
frames = [(30, 20, 690, 460, DIM, 2), (70, 55, 650, 425, MID, 3), (110, 90, 610, 390, MID, 3), (150, 125, 570, 355, AX, 3)]
for x0, y0, x1, y1, c, w in frames: d.rounded_rectangle([x0, y0, x1, y1], radius=22, outline=c, width=w)
for yy in range(30, 452, 12):
    for xx in range(40, 682, 12):
        if not (60 < xx < 660 and 45 < yy < 435): d.point((xx, yy), fill=MID)
for xx in range(82, 640, 14): d.line([(xx, 66), (xx + 6, 66)], fill=MID, width=3); d.line([(xx, 414), (xx + 6, 414)], fill=MID, width=3)
arc_arrow(d, 360, 240, 58, -60, 250, HI, 10); d.ellipse([344, 224, 376, 256], fill=HI)
for k, (tx, ty) in enumerate([(205, 170), (205, 310), (515, 170), (515, 310), (360, 150), (360, 330)]):
    d.line([(360, 240), (tx, ty)], fill=DIM, width=2); d.rectangle([tx - 15, ty - 11, tx + 15, ty + 11], fill=MID if k < 4 else AX)
im.save(f'{OUT}/anatomy.png')

# Context: tokens in the window over a long session. Sawtooth: the window fills, compaction cuts it
# to a summary plus re-read files, and it fills again; the limit is dashed.
im, d = new()
x0, x1, yb, yt = 50, 690, 440, 60
d.line([(x0, yb), (x1, yb)], fill=AX, width=2); d.line([(x0, yb), (x0, yt - 10)], fill=AX, width=2)
lim = yt + 20; dashed(d, lim, x0, x1, MID)
random.seed(3); x, v, pts = x0, 0.06, []
floors = []
while x < x1:
    pts.append((x, yb - v * (yb - yt))); x += 4
    v += random.uniform(0.002, 0.016) * (3 if random.random() < .05 else 1)
    if v >= 0.86:
        pts.append((x, yb - 0.86 * (yb - yt))); v = random.uniform(0.12, 0.2); pts.append((x, yb - v * (yb - yt))); floors.append((x, v))
for i in range(len(pts) - 1):
    xa, ya = pts[i]; xb, yb2 = pts[i + 1]
    if xa != xb:
        for xx in range(int(xa), int(xb)): d.line([(xx, yb), (xx, ya)], fill=DIM)
d.line(pts, fill=HI, width=4)
for fx, fv in floors: d.rectangle([fx - 4, yb - fv * (yb - yt) - 4, fx + 4, yb - fv * (yb - yt) + 4], fill=HI)
im.save(f'{OUT}/context.png')

# Harness: Terminal-Bench 2.0, the same Claude model in Terminus 2 (outline) and in Claude Code (bright).
im, d = new()
TB = [(57.8, 52.1), (42.8, 40.1), (38.0, 34.8), (28.3, 27.5)]  # Opus 4.5, Sonnet 4.5, Opus 4.1, Haiku 4.5
x0, yb, yt = 70, 440, 40; sc = (yb - yt) / 70
d.line([(x0 - 20, yb), (690, yb)], fill=AX, width=2)
for g in (10, 20, 30, 40, 50, 60): dashed(d, yb - g * sc, x0 - 20, 690, DIM)
for i, (t2, cc) in enumerate(TB):
    gx = x0 + 20 + i * 155
    d.rectangle([gx, yb - t2 * sc, gx + 56, yb], outline=MID, width=4)
    d.rectangle([gx + 64, yb - cc * sc, gx + 120, yb], fill=HI)
im.save(f'{OUT}/harness.png')

# Months: agent pull requests opened per month in AIDev v5, stacked: Claude Code (bright, bottom), Codex,
# Copilot, other agents (dimmer upward).
im, d = new()
M = [m for m in D['months'] if m['mo'] >= '2025-02']
top = max(m['cc'] + m['codex'] + m['copilot'] + m['other'] for m in M)
x0, x1, yb, yt = 50, 690, 450, 40
d.line([(x0, yb), (x1, yb)], fill=AX, width=2)
for g in range(250000, top + 1, 250000): dashed(d, yb - g / top * (yb - yt), x0, x1, DIM)
bw = (x1 - x0) / len(M)
for i, m in enumerate(M):
    bx = x0 + i * bw + 5; y = yb
    for k, c in (('cc', HI), ('codex', MID), ('copilot', AX - 40), ('other', DIM)):
        hgt = m[k] / top * (yb - yt)
        if hgt >= 1: d.rectangle([bx, y - hgt, bx + bw - 10, y], fill=c)
        y -= hgt; d.line([(bx, y), (bx + bw - 10, y)], fill=BG, width=2)
im.save(f'{OUT}/months.png')

# Models: which model the commits in Claude Code PRs name in their Co-Authored-By line, by month (share of
# commits). Bottom to top: no trailer (dim), the generic "Claude" (mid outline), Opus (bright), Sonnet, Haiku.
im, d = new()
mm = {}
for mo, f, n in D['models_by_month']: mm.setdefault(mo, {})[f] = n
mos = [m for m in sorted(mm) if '2025-03' <= m <= '2026-03']
x0, x1, yb, yt = 40, 690, 450, 40; bw = (x1 - x0) / len(mos)
for i, mo in enumerate(mos):
    t = sum(mm[mo].values()); bx = x0 + i * bw + 4; y = yb
    for f, c in (('none', DIM), ('Claude', AX - 30), ('Opus', HI), ('Sonnet', MID), ('Haiku', AX)):
        hgt = mm[mo].get(f, 0) / t * (yb - yt)
        if hgt >= 1:
            if f == 'Claude': d.rectangle([bx + 2, y - hgt + 2, bx + bw - 10, y - 2], outline=c, width=3)
            else: d.rectangle([bx, y - hgt, bx + bw - 8, y], fill=c)
        y -= hgt
d.line([(x0, yb + 2), (x1, yb + 2)], fill=AX, width=2)
im.save(f'{OUT}/models.png')

# Advisories: the 29 GitHub advisories for the npm package, June 2025 to October 2026, one mark per advisory
# by month, in four rows: shell-command checks bypassed, code run before trust, sandbox escapes, other.
CV = [('2025-06', 3), ('2025-08', 3), ('2025-08', 0), ('2025-08', 3), ('2025-09', 1), ('2025-09', 0), ('2025-09', 0), ('2025-09', 1),
      ('2025-10', 1), ('2025-10', 3), ('2025-11', 1), ('2025-11', 0), ('2025-12', 0), ('2026-01', 1), ('2026-02', 3), ('2026-02', 0),
      ('2026-02', 0), ('2026-02', 0), ('2026-02', 0), ('2026-02', 3), ('2026-02', 2), ('2026-03', 1), ('2026-04', 3), ('2026-04', 2),
      ('2026-04', 1), ('2026-06', 3), ('2026-06', 3), ('2026-07', 2), ('2026-10', 3)]
months = [f'{y}-{m:02d}' for y in (2025, 2026) for m in range(1, 13) if '2025-06' <= f'{y}-{m:02d}' <= '2026-10']
im, d = new()
x0, x1 = 50, 690; step = (x1 - x0) / len(months); rows = [100, 200, 300, 400]
for r in rows: dashed(d, r, x0, x1, DIM)
seen = {}
for mo, cls in CV:
    k = (mo, cls); n = seen.get(k, 0); seen[k] = n + 1
    cx = x0 + (months.index(mo) + .5) * step; cy = rows[cls] - n * 22 + (11 if n else 0) * 0
    cy = rows[cls] - n * 22
    s = 9
    if cls == 2: d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=HI)
    elif cls == 0: d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=MID)
    elif cls == 1: d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=HI, width=4)
    else: d.ellipse([cx - s + 3, cy - s + 3, cx + s - 3, cy + s - 3], fill=AX - 40)
sb = x0 + (months.index('2025-10') + .5) * step
for yy in range(40, 450, 14): d.line([(sb, yy), (sb, yy + 6)], fill=HI, width=2)
im.save(f'{OUT}/advisories.png')

# Size: merge rate by size of change (lines added plus deleted) in repositories with over 100 stars,
# Claude Code (bright) against all other agents (outline), four size bands from tiny to over 1,000 lines.
im, d = new()
bs = {}
for s, cc, n, m in D['by_size']: bs.setdefault(s, {})[cc] = m
x0, yb, yt = 70, 440, 40; sc = (yb - yt) / 0.9
d.line([(x0 - 20, yb), (690, yb)], fill=AX, width=2)
for g in (.2, .4, .6, .8): dashed(d, yb - g * sc, x0 - 20, 690, DIM)
for i, s in enumerate(sorted(bs)):
    gx = x0 + 20 + i * 155
    d.rectangle([gx, yb - bs[s][False] * sc, gx + 56, yb], outline=MID, width=4)
    d.rectangle([gx + 64, yb - bs[s][True] * sc, gx + 120, yb], fill=HI)
im.save(f'{OUT}/size.png')
print('ok')
