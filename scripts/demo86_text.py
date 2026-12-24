# Fetches pages for article 7.01 into the git-ignored scripts/demo86_cache/pages and prints the passages around
# given keywords, so claims can be checked against their sources. Not republished.
# Usage: python3 scripts/demo86_text.py URL [keyword ...]
import sys, os, re, hashlib, subprocess, html
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo86_cache/pages'; os.makedirs(C, exist_ok=True)
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'
def text(url):
    p = f'{C}/{hashlib.sha1(url.encode()).hexdigest()[:16]}.html'
    if not os.path.exists(p) or os.path.getsize(p) < 500:
        subprocess.run(['curl', '-sL', '-m', '40', '-A', UA, '-o', p, url])
    s = open(p, errors='ignore').read()
    s = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', s)
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)))
if __name__ == '__main__':
    url, kws = sys.argv[1], sys.argv[2:]
    t = text(url); print('LEN', len(t))
    if not kws: print(t[:3000])
    for k in kws:
        for m in list(re.finditer(re.escape(k), t, re.I))[:3]:
            print(f'[{k}]', t[max(0, m.start() - 300): m.end() + 400]); print('--')
