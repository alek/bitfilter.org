# Demonstrations for article 4.04 (post-internet art). Runs in about a minute.
# (1) OpenAlex per-year counts of works whose title or abstract mention a phrase (no email sent; cached in demo52_openalex.json).
# (2) Co-occurrence: share of "art" works per year that also mention generative AI terms.
# (3) Circulation as erosion: an original test image re-shared 100 times (downscale, upscale, JPEG re-encode),
#     measuring what survives: PSNR against the original, edge energy and the number of distinct colors.
import os, json, time, urllib.request, urllib.parse, io, math
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = f'{HERE}/demo52_openalex.json'
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
OUT = {}

def oa(filt, key):
    if key in cache: return cache[key]
    u = 'https://api.openalex.org/works?group_by=publication_year&filter=' + filt + ',publication_year:2000-2025'
    d = None
    for k in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'bitfilter-demo52'}), timeout=30)); break
        except Exception: time.sleep(3 + 3 * k)
    cache[key] = {g['key']: g['count'] for g in d['group_by']}
    json.dump(cache, open(CACHE, 'w'), indent=0); time.sleep(1)
    return cache[key]
def s(phrase): return 'title_and_abstract.search:' + urllib.parse.quote('"' + phrase + '"')
def win(d, a, b): return sum(v for k, v in d.items() if a <= int(k) <= b)

PH = ['net art', 'internet art', 'post-internet', 'postinternet', 'post-digital', 'new media art', 'new aesthetic',
      'poor image', 'operational image', 'glitch art', 'crypto art', 'NFT art', 'generative art', 'AI art', 'AI-generated art',
      'avant-garde']
cnt = []
for ph in PH:
    d = oa(s(ph), ph)
    peak = max(d, key=lambda k: d[k]) if d else None
    cnt.append({'phrase': ph, 'by_year': d, 'total': sum(d.values()), 'peak_year': peak,
                'r2010_14': round(win(d, 2010, 2014) / 5, 1), 'r2015_19': round(win(d, 2015, 2019) / 5, 1), 'r2020_22': round(win(d, 2020, 2022) / 3, 1), 'r2023_25': round(win(d, 2023, 2025) / 3, 1)})
OUT['counts'] = {'retrieved': time.strftime('%B %-d, %Y'), 'phrases': cnt}

# Co-occurrence: of works mentioning "art" plus "internet", or "avant-garde", how many also mention generative AI
co = {}
for base in ['avant-garde', 'contemporary art']:
    a = oa(s(base), base)
    b = oa(s(base) + ',' + 'title_and_abstract.search:' + urllib.parse.quote('"artificial intelligence" OR "generative AI" OR "machine learning"'), base + ' + AI')
    co[base] = {y: {'all': a.get(y, 0), 'ai': b.get(y, 0), 'share': round(b.get(y, 0) / a[y], 4) if a.get(y) else None} for y in sorted(a)}
OUT['cooccurrence'] = co

# Circulation as erosion
from PIL import Image, ImageDraw, ImageFilter
import random
random.seed(52)
W, H = 720, 480
im = Image.new('RGB', (W, H), (16, 16, 20)); d = ImageDraw.Draw(im)
for i in range(46):  # an original composition: overlapping translucent bands and a thin grid
    x0, y0 = random.randint(-100, W), random.randint(-60, H)
    col = tuple(random.randint(40, 255) for _ in range(3))
    d.rectangle([x0, y0, x0 + random.randint(30, 260), y0 + random.randint(8, 90)], fill=col)
for x in range(0, W, 24): d.line([x, 0, x, H], fill=(230, 230, 230), width=1)
for y in range(0, H, 24): d.line([0, y, W, y], fill=(230, 230, 230), width=1)
d.ellipse([W / 2 - 110, H / 2 - 110, W / 2 + 110, H / 2 + 110], outline=(255, 255, 255), width=3)
orig = im.copy()
def psnr(a, b):
    pa, pb = a.tobytes(), b.tobytes()
    mse = sum((x - y) ** 2 for x, y in zip(pa, pb)) / len(pa)
    return 99.0 if mse == 0 else round(10 * math.log10(255 ** 2 / mse), 2)
def edge(a):
    e = a.convert('L').filter(ImageFilter.FIND_EDGES); px = e.tobytes()
    return round(sum(px) / len(px), 3)
def colors(a): return len(a.getcolors(W * H) or [])
rows = []; cur = orig.copy(); snaps = {}
for g in range(0, 101):
    if g in (0, 1, 5, 20, 100):
        rows.append({'gen': g, 'psnr': psnr(orig, cur), 'edge': edge(cur), 'colors': colors(cur), 'jpeg_bytes': None})
        snaps[g] = cur.copy()
    # one "share": a platform resizes to 80% and back, then re-encodes at quality 75
    small = cur.resize((int(W * 0.8), int(H * 0.8)), Image.BILINEAR).resize((W, H), Image.BILINEAR)
    buf = io.BytesIO(); small.save(buf, 'JPEG', quality=75); size = buf.tell(); buf.seek(0)
    cur = Image.open(buf).convert('RGB')
    if g + 1 in (1, 5, 20, 100): pass
    rows[-1]['jpeg_bytes'] = rows[-1]['jpeg_bytes'] or size
OUT['erosion'] = {'rule': 'each share: bilinear downscale to 80 percent, upscale back, JPEG quality 75', 'rows': rows,
                  'edge_ratio_100': round(rows[-1]['edge'] / rows[0]['edge'], 3), 'color_ratio_100': round(rows[-1]['colors'] / rows[0]['colors'], 4)}
os.makedirs(f'{HERE}/demo52_img', exist_ok=True)
for g, a in snaps.items(): a.save(f'{HERE}/demo52_img/gen{g:03d}.png')
json.dump(OUT, open(f'{HERE}/demo52_out.json', 'w'), indent=1)
for c in cnt: print(f"{c['phrase']:18s} total {c['total']:7d} peak {c['peak_year']}  {c['r2010_14']:7.1f} {c['r2015_19']:7.1f} {c['r2020_22']:7.1f} {c['r2023_25']:7.1f}")
for b, v in co.items(): print(b, {y: v[y]['share'] for y in ('2010', '2015', '2020', '2022', '2023', '2024', '2025') if y in v})
print(json.dumps(OUT['erosion'], indent=0))
