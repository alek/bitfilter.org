# Figures for article 7.05: python3 scripts/art90.py issues/7/articles/05/images
# Grayscale, no text (the captions in the article carry the labels); the page dithers them. Data from
# scripts/demo90_out.json.
import os, sys, json, math
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo90_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: Rule 30 unfolding from one live cell at the top center (the first 480 rows, the central 720 cells, from the
# demonstration). Cells inside the light cone are drawn bright near the seed and dimmer as the rows descend, so the
# picture reads as a short description becoming a long, irreducible history; outside the cone is empty.
rows = D['rule30_rows_for_figure']
im, d = new(0)
for y, r in enumerate(rows):
    v = int(255 - 150 * y / len(rows))
    for x, c in enumerate(r):
        if c == '1': im.putpixel((x, y), v)
im.save(f'{OUT}/cover.png')

# Store or compute: one pair of points per object. Horizontal: description length in bytes (log scale, 10 B to 2 MB);
# vertical: time to reproduce the object from that description (log scale, 0.1 ms at the bottom to 100 s at the top).
# A hollow square marks the literal description (lzma), a filled disc the program; a line joins the two.
# True randomness has only the literal, drawn at the floor.
X = lambda b: 50 + (W - 100) * (math.log10(b) - 1) / (math.log10(2e6) - 1)
Y = lambda s: H - 40 - (H - 80) * (math.log10(max(s, 1e-4)) + 4) / 6
im, d = new(0)
for e in range(1, 7): d.line([(X(10 ** e), 40), (X(10 ** e), H - 40)], fill=40)
for e in range(-4, 3): d.line([(50, Y(10 ** e)), (W - 50, Y(10 ** e))], fill=40)
for o in D['objects']:
    lx, ly = X(o['lzma_bytes']), Y(o['lzma_decode_s'] or 1e-4)
    if o['program_bytes']:
        px, py = X(o['program_bytes']), Y(o['program_s'])
        d.line([(lx, ly), (px, py)], fill=120, width=1)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=255)
    d.rectangle([lx - 6, ly - 6, lx + 6, ly + 6], outline=255, width=2)
im.save(f'{OUT}/store.png')

# Checkpoints: Rule 30, 4,000 rows. Horizontal: compressed bytes stored (log, 50 B to 2 MB); vertical: mean time to
# produce a random row (log, 0.0005 ms to 3 ms). One disc per checkpoint spacing k = 1 ... 4000, joined.
C = D['rule30_checkpoints']['curve']
X2 = lambda b: 50 + (W - 100) * (math.log10(b) - math.log10(50)) / (math.log10(2e6) - math.log10(50))
Y2 = lambda ms: H - 40 - (H - 80) * (math.log10(ms) - math.log10(5e-4)) / (math.log10(3) - math.log10(5e-4))
im, d = new(0)
pts = [(X2(c['lzma_bytes']), Y2(c['mean_access_ms'])) for c in C]
d.line(pts, fill=150, width=2)
for x, y in pts: d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=255)
im.save(f'{OUT}/checkpoints.png')

# Bergson: four horizontal bars on a log scale (10 KB at the left edge to 1 GB at the right): the text as UTF-8, the
# text coded by lzma, the text coded by GPT-2 (ideal arithmetic code length), and GPT-2's weights in 32-bit floats.
B = D['bergson']
vals = [B['utf8_bytes'], B['lzma_bytes'], B['gpt2_bytes'], B['gpt2_weight_bytes_fp32']]
Xb = lambda b: 40 + (W - 80) * (math.log10(b) - 4) / 5
im, d = new(0)
for i, v in enumerate(vals):
    y = 70 + i * 95
    d.rectangle([40, y, Xb(v), y + 55], fill=235 if i < 3 else 150)
im.save(f'{OUT}/bergson.png')
print('figures written')
