# Figures for article 4.07: python3 scripts/art55.py issues/4/articles/07/images
# Greyscale, no text. The spectrogram and pattern grid come from the piece made by scripts/demo55.py; the map is schematic.
import os, sys, json, math, wave
import numpy as np
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo55_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def euclid(k, n=16, rot=0):
    pat = [1 if (i * k) % n < k else 0 for i in range(n)]
    return pat[-rot % n:] + pat[:-rot % n] if rot else pat

# Cover: Euclidean rhythms as concentric rings. Ring r carries E(k, 16) with k = 1..13, each rotated a little more.
im, d = new(); cx, cy = W / 2, H / 2
for r in range(13):
    k = r + 1; R = 30 + r * 16; pat = euclid(k, 16, r)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=DIM, width=1)
    pts = []
    for i, v in enumerate(pat):
        a = 2 * math.pi * i / 16 - math.pi / 2 + r * 0.06
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        if v:
            s = 4 if r % 4 else 6
            d.ellipse([x - s, y - s, x + s, y + s], fill=HI if r % 4 == 0 else MID); pts.append((x, y))
    if len(pts) > 2 and r % 4 == 0: d.polygon(pts, outline=HI)
im.save(f'{OUT}/cover.png')

# Patterns: the low layer of the piece, 20 bars (rows) by 16 steps (columns); bright cells are onsets.
im, d = new(); P = D['piece']['low_patterns_by_bar']
cw, ch = (W - 120) / 16, (H - 60) / len(P)
for r, row in enumerate(P):
    for c, v in enumerate(row):
        x, y = 60 + c * cw, 30 + r * ch
        d.rectangle([x + 2, y + 2, x + cw - 2, y + ch - 2], fill=HI if v == 'x' else 25, outline=DIM if c % 4 == 0 else None)
im.save(f'{OUT}/patterns.png')

# Spectrogram of piece.wav: time left to right (50 s), log frequency 40 Hz (bottom) to 8 kHz (top), log magnitude.
with wave.open(f'{OUT}/piece.wav') as w:
    sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(float) / 32768
n, hop = 2048, 256; win = np.hanning(n)
frames = np.stack([x[i:i + n] * win for i in range(0, len(x) - n, hop)])
S = np.abs(np.fft.rfft(frames, axis=1)) + 1e-9; f = np.fft.rfftfreq(n, 1 / sr)
fl = np.geomspace(40, 8000, H)
cols = np.linspace(0, len(S) - 1, W).astype(int)
idx = np.searchsorted(f, fl)
M = 20 * np.log10(S[cols][:, idx]).T[::-1]
M = np.clip((M - (M.max() - 70)) / 70, 0, 1) ** 1.3
Image.fromarray((M * 245).astype('uint8'), 'L').save(f'{OUT}/spectrogram.png')

# Map: a schematic equirectangular plot (no base map). Dim dots: historical centers; bright: scenes active in the 2020s.
# Lines: documented links in the text (Rotherham to Kampala, Rome to Durban, Kampala to Dar es Salaam).
im, d = new()
L0, L1, A0, A1 = -110, 130, -35, 62
def P_(lat, lon): return (20 + (W - 40) * (lon - L0) / (L1 - L0), 20 + (H - 40) * (A1 - lat) / (A1 - A0))
for lon in range(-100, 131, 20): d.line([P_(A1, lon), P_(A0, lon)], fill=22)
for lat in range(-30, 61, 15): d.line([P_(lat, L0), P_(lat, L1)], fill=22)
d.line([P_(0, L0), P_(0, L1)], fill=45)
old = [(53.38, -1.47), (53.62, -2.16), (51.5, -0.13), (48.86, 2.35), (50.94, 6.96), (42.33, -83.05), (50.83, 12.92),
       (48.2, 16.37), (50.11, 8.68), (52.37, 4.9), (41.39, 2.17)]
new_ = [(0.35, 32.58), (-6.79, 39.21), (-29.86, 31.02), (38.72, -9.14), (19.43, -99.13), (31.23, 121.47), (-8.65, 115.22),
        (41.72, 44.79), (45.44, 12.33), (52.52, 13.4), (50.06, 19.94), (45.5, -73.57), (52.08, 4.3), (41.88, -87.63)]
links = [((53.43, -1.36), (0.35, 32.58)), ((41.9, 12.5), (-29.86, 31.02)), ((0.35, 32.58), (-6.79, 39.21))]
for a, b in links: d.line([P_(*a), P_(*b)], fill=MID, width=2)
for la, lo in old:
    x, y = P_(la, lo); d.ellipse([x - 5, y - 5, x + 5, y + 5], outline=AX, width=2)
for la, lo in new_:
    x, y = P_(la, lo); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=HI)
im.save(f'{OUT}/map.png')
print('ok')
