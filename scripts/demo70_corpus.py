# Corpus loader for article 5.10: Bklyn Sounds (Bklyner, June-September 2021) and Dada Strain (Substack, 2021-2026).
# Reads only the local cache (scripts/demo70_cache, gitignored); scripts/demo70_fetch.py fills it.
import json, glob, os, re, html
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo70_cache'

def _text(h):
    h = re.sub(r'<div[^>]*class="[^"]*(?:embed|captioned)[^"]*".*?</div>', '\n', h, flags=re.S) if False else h
    t = re.sub(r'<(p|li|h\d|br|div|figcaption)[^>]*>', '\n', h); t = re.sub(r'<[^>]+>', '', t)
    return re.sub(r'\n\s*\n+', '\n', html.unescape(t)).strip()

def posts():
    out = []
    for x in json.load(open(f'{C}/bklyner/_keep.json')):
        s = open(f"{C}/bklyner/{x['file']}").read()
        m = re.search(r'<section class="gh-content.*?</section>', s, re.S) or re.search(r'<article.*?</article>', s, re.S)
        h = m.group(0) if m else s
        t = _text(h)
        out.append(dict(src='bklyner', url=x['url'], date=x['date'], title=html.unescape(x['title']), audience='everyone',
                        words=len(t.split()), full_words=len(t.split()), html=h, text=t))
    for f in sorted(glob.glob(f'{C}/substack/*.json')):
        if os.path.basename(f).startswith('_'): continue
        d = json.load(open(f)); h = d.get('body_html') or ''
        t = _text(h)
        out.append(dict(src='substack', url=d.get('canonical_url') or f"https://dadastrain.substack.com/p/{d['slug']}", date=d['post_date'][:10],
                        title=d['title'], audience=d.get('audience'), words=len(t.split()), full_words=d.get('wordcount') or 0, html=h, text=t,
                        bylines=[b.get('name') for b in d.get('publishedBylines') or []]))
    out.sort(key=lambda p: p['date'])
    return out
