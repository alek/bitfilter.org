# Figures for article 7.04: python3 scripts/art89.py issues/7/articles/04/images
# Grayscale, no text (the captions in the article carry the labels); the page dithers them. Data from
# scripts/demo89_out.json.
import os, sys, json, math, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo89_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# Cover: a bundle of 48 fibers drawn as faint horizontal strands that sag slightly, like cable on a seabed. Along them
# travel the pieces in which one page of bitfilter.org crossed the network (demo stage "page", best of five runs): the
# bytes of each decrypted read are cut into TCP segments of at most 1,448 bytes, each drawn as a short bright dash with a
# fading tail. A segment's position along the strand is its read's arrival time, mapped from the first byte to the last
# (the handshakes are left out), plus a little seeded jitter; the strand it rides is chosen at random (seeded). Most of
# the picture is the empty glass between the pieces.
P = D['page']['best']; T = P['done_ms']; sizes = P['read_sizes']; times = P['read_times']
rnd = random.Random(704)
im, d = new(0)
N = 48; y0, y1 = 70, 410
def ystrand(k, x): return y0 + (y1 - y0) * k / (N - 1) + 9 * math.sin(math.pi * x / W) + 2 * math.sin(k + x / 90)
for k in range(N):
    pts = [(x, ystrand(k, x)) for x in range(0, W + 1, 8)]
    d.line(pts, fill=34 + (k % 3) * 6, width=1)
t0, t1 = times[0], times[-1]; mx = max(sizes)
for t, nbytes in zip(times, sizes):
    for seg in range(math.ceil(nbytes / 1448)):
        k = rnd.randrange(N)
        x = 60 + (W - 120) * (t - t0) / max(t1 - t0, 1) + rnd.uniform(-26, 26)
        L = rnd.uniform(10, 26)
        for dx in range(int(L)):
            xx = x - dx
            d.point((xx, ystrand(k, xx)), fill=int(255 - 190 * dx / L))
        d.point((x + 1, ystrand(k, x + 1)), fill=255)
im.save(f'{OUT}/cover.png')

# Cable lengths: one thin vertical bar per cable in service, sorted from shortest to longest, height on a log scale
# (10 km at the bottom to 50,000 km at the top); a faint horizontal rule at 1,000 km.
L = D['cables']['lengths_km']
im, d = new(0)
lo, hi = math.log10(10), math.log10(50000)
Y = lambda v: H - 40 - (H - 80) * (math.log10(max(v, 10)) - lo) / (hi - lo)
n = len(L); bw = (W - 80) / n
d.line([(40, Y(1000)), (W - 40, Y(1000))], fill=90)
for i, v in enumerate(sorted(L)):
    x = 40 + i * bw
    d.rectangle([x, Y(v), x + max(bw - 0.3, 0.6), H - 40], fill=230)
im.save(f'{OUT}/cables.png')

# Traceroutes: one line per mirror, hop number across (hops 4 onward; the first three are dropped for privacy),
# round-trip time up (0 to 400 ms); silent hops leave gaps; a dashed horizontal tick at the right edge marks each
# destination's fiber floor (twice the great-circle distance at the speed of light in glass).
M = D['trace']['mirrors']
im, d = new(0)
maxhop = max(h['hop'] for m in M for h in m['hops']) if M else 30
X = lambda hop: 50 + (W - 110) * (hop - 4) / max(maxhop - 4, 1)
Yr = lambda ms: H - 40 - (H - 80) * min(ms, 400) / 400
shades = [255, 205, 160, 120, 85]
for m, s in zip(sorted(M, key=lambda m: -(m['ping_min_ms'] or 0)), shades):
    prev = None
    for h in m['hops']:
        if h['rtt_ms'] is None: prev = None; continue
        p = (X(h['hop']), Yr(h['rtt_ms']))
        if prev: d.line([prev, p], fill=s, width=2)
        d.ellipse([p[0] - 2, p[1] - 2, p[0] + 2, p[1] + 2], fill=s)
        prev = p
    f = Yr(m['fiber_floor_ms'])
    for xx in range(W - 50, W - 20, 6): d.line([(xx, f), (xx + 3, f)], fill=s, width=2)
im.save(f'{OUT}/trace.png')

# A page in pieces: time runs left to right across the whole fetch (0 to done); the bands are the connection phases
# (TCP handshake, TLS handshake, waiting for the first byte) in dim gray; each read is a bright bar whose height is
# its size in bytes (linear, largest read at the top).
im, d = new(0)
Xt = lambda ms: 40 + (W - 80) * ms / T
d.rectangle([Xt(0), 60, Xt(P['tcp_ms']), H - 40], fill=40)
d.rectangle([Xt(P['tcp_ms']), 60, Xt(P['tcp_ms'] + P['tls_ms']), H - 40], fill=60)
d.rectangle([Xt(P['tcp_ms'] + P['tls_ms']), 60, Xt(P['first_byte_ms']), H - 40], fill=25)
for t, n in zip(times, sizes):
    x = Xt(t); h = (H - 110) * n / mx
    d.rectangle([x - 1.5, H - 40 - h, x + 1.5, H - 40], fill=250)
d.line([(40, H - 40), (W - 40, H - 40)], fill=120)
im.save(f'{OUT}/page.png')
print('figures written to', OUT)
