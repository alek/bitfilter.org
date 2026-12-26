# Fetches a web page or PDF cited in article 7.07 into the git-ignored scripts/demo92_cache/pages/ and prints plain
# text around keywords, so the article's summaries can be checked against the source. Reading only.
# Usage: python3 scripts/demo92_text.py URL [keyword ...]   (PDF text via pypdf; run with the Xcode python3)
import sys, os, re, hashlib, subprocess, html as H
HERE = os.path.dirname(os.path.abspath(__file__)); D = f'{HERE}/demo92_cache/pages'; os.makedirs(D, exist_ok=True)
url, keys = sys.argv[1], sys.argv[2:]
f = f'{D}/{hashlib.sha1(url.encode()).hexdigest()[:16]}'
if not os.path.exists(f):
    subprocess.run(['curl', '-sL', '-m', '60', '-o', f, '-A', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36', url])
raw = open(f, 'rb').read()
if raw[:4] == b'%PDF':
    import pypdf, io
    t = ' '.join((p.extract_text() or '') for p in pypdf.PdfReader(io.BytesIO(raw)).pages)
else:
    t = raw.decode('utf-8', 'ignore')
    t = re.sub(r'(?s)<(script|style).*?</\1>', ' ', t); t = H.unescape(re.sub(r'<[^>]+>', ' ', t))
t = re.sub(r'\s+', ' ', t)
print(len(t), 'chars')
if not keys: print(t[:3000])
for k in keys:
    for m in list(re.finditer(re.escape(k), t, re.I))[:3]:
        print(f'--[{k}]--', t[max(0, m.start() - 350):m.end() + 450])
