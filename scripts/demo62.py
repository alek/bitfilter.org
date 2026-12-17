# Demonstrations for article 5.02 (collage): python3 scripts/demo62.py IMAGE_DIR
# IMAGE_DIR holds three public-domain images from Wikimedia Commons (960 px wide):
#   Johannes_Vermeer_-_Het_melkmeisje_-_Google_Art_Project.jpg  (target)
#   Tsunami_by_hokusai_19th_century.jpg, The_Earth_seen_from_Apollo_17.jpg  (the "corpus")
# 1. Patch mosaics: rebuild the target from square cuttings of the corpus at four patch sizes,
#    measuring fidelity and how attribution to sources spreads as cuttings shrink.
# Writes scripts/demo62_out.json and grayscale mosaics to scripts/demo62_mosaics/. Runs in a few seconds.
import sys, os, json, math, time, urllib.request
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = sys.argv[1]
OUT = {}
def load(name, w):
    im = Image.open(os.path.join(SRC, name)).convert('L')
    h = round(im.height * w / im.width)
    return np.asarray(im.resize((w, h), Image.LANCZOS), dtype=np.float64) / 255.0
target = load('Johannes_Vermeer_-_Het_melkmeisje_-_Google_Art_Project.jpg', 192)[:216]
corpus = {'wave': load('Tsunami_by_hokusai_19th_century.jpg', 360), 'earth': load('The_Earth_seen_from_Apollo_17.jpg', 300)}

def cuttings(p):
    P, origin = [], []
    for k, im in corpus.items():
        s = max(1, p // 2)
        for y in range(0, im.shape[0] - p + 1, s):
            for x in range(0, im.shape[1] - p + 1, s):
                P.append(im[y:y + p, x:x + p].ravel()); origin.append((k, y, x))
    return np.stack(P), origin

os.makedirs(f'{HERE}/demo62_mosaics', exist_ok=True)
res = []
for p in (24, 12, 6, 3):
    P, origin = cuttings(p); PP = (P ** 2).sum(1)
    H, W = (target.shape[0] // p) * p, (target.shape[1] // p) * p
    T = target[:H, :W]; out = np.zeros_like(T); used = []
    for y in range(0, H, p):
        rows = np.stack([T[y:y + p, x:x + p].ravel() for x in range(0, W, p)])
        d = PP[None, :] - 2 * rows @ P.T
        best = d.argmin(1)
        for j, b in enumerate(best):
            out[y:y + p, j * p:(j + 1) * p] = P[b].reshape(p, p); used.append(int(b))
    corr = float(np.corrcoef(T.ravel(), out.ravel())[0, 1])
    rmse = float(np.sqrt(((T - out) ** 2).mean()))
    cnt = np.bincount(used, minlength=len(P)); cnt = cnt[cnt > 0]; q = cnt / cnt.sum()
    ent = float(-(q * np.log2(q)).sum())
    share_wave = sum(1 for b in used if origin[b][0] == 'wave') / len(used)
    res.append({'patch': p, 'cuttings_available': len(P), 'cuts': len(used), 'distinct_sources': int(len(cnt)),
                'top_share': float(q.max()), 'entropy_bits': ent, 'max_entropy_bits': math.log2(len(used)),
                'share_wave': share_wave, 'corr': corr, 'rmse': rmse})
    Image.fromarray((out * 255).astype(np.uint8)).save(f'{HERE}/demo62_mosaics/mosaic_{p}.png')
    print(res[-1])
Image.fromarray((target * 255).astype(np.uint8)).save(f'{HERE}/demo62_mosaics/target.png')
OUT['mosaic'] = res
for k, v in corpus.items(): Image.fromarray((v * 255).astype(np.uint8)).save(f'{HERE}/demo62_mosaics/corpus_{k}.png')

json.dump(OUT, open(f'{HERE}/demo62_out.json', 'w'), indent=1)
