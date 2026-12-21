# Figures for article 6.10: python3 scripts/art83.py issues/6/articles/10/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo83_out.json.
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo83_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: a maze grown by randomized depth-first search on a coarse grid, drawn as thin bright paths; a brighter
# trail enters from the left edge and wanders through the turns without reaching the far side.
random.seed(610)
im, d = new(4)
cw, ch = 36, 24; step = 20; ox, oy = 0, 0
seen = set(); edges = []
stack = [(0, ch // 2)]; seen.add(stack[0])
while stack:
    x, y = stack[-1]
    nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < cw and 0 <= y + dy < ch and (x + dx, y + dy) not in seen]
    if not nb: stack.pop(); continue
    n = random.choice(nb); seen.add(n); edges.append(((x, y), n)); stack.append(n)
P = lambda c: (ox + 10 + c[0] * step, oy + 10 + c[1] * step)
for a_, b_ in edges: d.line([P(a_), P(b_)], fill=70, width=2)
adj = {}
for a_, b_ in edges: adj.setdefault(a_, []).append(b_); adj.setdefault(b_, []).append(a_)
cur = (0, ch // 2); trail = [cur]; prev = None
for _ in range(260):
    opts = [n for n in adj.get(cur, []) if n != prev] or adj.get(cur, [])
    nxt = random.choice(opts); prev, cur = cur, nxt; trail.append(cur)
d.line([(0, P(trail[0])[1]), P(trail[0])], fill=235, width=3)
for i in range(len(trail) - 1): d.line([P(trail[i]), P(trail[i + 1])], fill=235, width=3)
im.save(f'{OUT}/cover.png')

# robots.txt: for each token a light bar (named) and a dark-on-light bar (disallowed at root); training tokens on
# top, a gap, then search and user agents.
R = D['robots']['per_agent']
train = ['GPTBot', 'ClaudeBot', 'CCBot', 'Google-Extended', 'Applebot-Extended', 'meta-externalagent', 'Bytespider', 'anthropic-ai', 'cohere-ai', 'Amazonbot']
other = ['PerplexityBot', 'OAI-SearchBot', 'Claude-SearchBot', 'ChatGPT-User', 'Claude-User', 'Perplexity-User', 'Googlebot', 'Bingbot']
im, d = new()
rows = train + [None] + other; rh = (H - 30) / len(rows); x0 = 40; scale = (W - 70) / max(max(v['named'], v['blocked_root']) for v in R.values())
for i, t in enumerate(rows):
    if t is None: continue
    y = 15 + i * rh
    d.rectangle([x0, y + 2, x0 + R[t]['named'] * scale, y + rh * 0.45], fill=200)
    d.rectangle([x0, y + rh * 0.5, x0 + R[t]['blocked_root'] * scale, y + rh - 3], fill=110)
d.line([(x0, 10), (x0, H - 10)], fill=160)
for k in range(0, 151, 50): d.line([(x0 + k * scale, H - 12), (x0 + k * scale, H - 6)], fill=160)
im.save(f'{OUT}/robots.png')

# Babble: one row per class (real, markov1, markov2, markov3, llm); each page a dot at log10 perplexity; vertical line
# at the real pages' 99th percentile.
B = D['babble']; ks = ['real', 'markov1', 'markov2', 'markov3', 'llm']
vals = {k: B['ppl_values'][k] for k in ks}
lo = math.log10(min(min(v) for v in vals.values())) - 0.05; hi = math.log10(max(max(v) for v in vals.values())) + 0.05
X = lambda v: 40 + (W - 70) * (math.log10(v) - lo) / (hi - lo)
im, d = new()
rr = random.Random(1)
for i, k in enumerate(ks):
    yc = 60 + i * 85
    d.line([(40, yc + 30), (W - 30, yc + 30)], fill=50)
    for v in vals[k]:
        x = X(v); y = yc + rr.uniform(-22, 22)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=235 if k == 'real' else 150)
thr = sorted(vals['real'])[int(math.ceil(0.99 * len(vals['real']))) - 1]
for y in range(20, H - 10, 8): d.line([(X(thr), y), (X(thr), y + 4)], fill=255)
for p in (10, 100, 1000, 10000):
    if lo <= math.log10(p) <= hi: d.line([(X(p), H - 14), (X(p), H - 6)], fill=170)
im.save(f'{OUT}/babble.png')

# Tarpit model: four groups (policies), three bars each (fast maze, slow drip 60 s, slow drip 300 s), height = real
# pages as a share of the clean crawl, 2 percent tarpit hosts. A thin line at 100 percent.
T = D['tarpit']; clean = T['clean']['polite']['real_pages']
pols = ['naive', 'polite', 'page_budget', 'time_budget']; des = [('fast_maze', 60), ('slow_drip', 60), ('slow_drip', 300)]
im, d = new()
base, top = H - 30, 30
d.line([(30, top), (W - 20, top)], fill=90)
gw = (W - 60) / len(pols)
for i, p in enumerate(pols):
    for j, (dz, t) in enumerate(des):
        v = T[f'{dz}|0.02|{t}|{p}']['real_pages'] / clean
        x = 40 + i * gw + j * (gw - 30) / 3
        d.rectangle([x, base - (base - top) * v, x + (gw - 30) / 3 - 8, base], fill=[235, 160, 95][j])
d.line([(30, base), (W - 20, base)], fill=160)
im.save(f'{OUT}/tarpit.png')
print('ok')
