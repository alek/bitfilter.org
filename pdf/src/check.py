"""Checks bitfilter.pdf against the site's pages: every article's words, page numbers, links, bookmarks, stray layout."""
import collections, html, json, multiprocessing as mp, re, sys, unicodedata
import fitz
from build import ARTS, HERE, OUT, ROOT, num
PDF = HERE.parent / 'bitfilter.pdf'

norm = lambda s: re.sub(r'[\W_]+', '', unicodedata.normalize('NFKD', s).lower())

def source(a):
    h = open(ROOT / a['path'] / 'index.html').read()
    h = re.sub(r'<(script|style|title|label|annotation|math)\b.*?</\1>', ' ', h, flags=re.S)
    return [html.unescape(re.sub(r'<[^>]+>', '', p)) for p in re.findall(r'<(?:p|dd|td)\b[^>]*>(.*?)</(?:p|dd|td)>', h, re.S) if 'katex' not in p]

def one(args):
    a, start, n = args
    d = fitz.open(PDF); out = {'k': num(a), 'bad': [], 'off': [], 'blank': [], 'holes': 0}
    text = ''
    for i in range(start - 1, start - 1 + n):
        p = d[i]; words = p.get_text('words', flags=0); W, H = p.rect.width, p.rect.height
        if not words: out['blank'].append(i + 1)
        off = [w[4] for w in words if w[0] < -1 or w[2] > W - 12 or w[3] > H + 1]
        if off: out['off'].append((i + 1, off[:4]))
        if i >= start:
            foot = sorted((w[2], w[0], w[4]) for w in words if w[1] > H - 42)
            if not foot or foot[-1][2] != str(i + 1) or foot[-2][0] > foot[-1][1] - 6: out['bad'].append(('folio', i + 1, foot[-2:]))
            body = [w[3] for w in words if w[1] < H - 45]
            if i < start + n - 2 and body and max(body) < H * 0.6: out['holes'] += 1
        # Hyphens added at line ends are dropped with the other punctuation.
        text += ''.join(w[4] for w in words if not (i >= start and w[1] > H - 42))
    text = norm(text)
    for s in source(a):
        s = norm(s)
        # Paragraphs can continue in the next column, page or cell, so look for pieces of them.
        for j in range(0, max(1, len(s) - 11), 40):
            piece = s[j:j + 12]
            if piece and piece not in text: out.setdefault('lost', []).append(piece)
    out['pieces'] = sum(max(1, len(norm(s)) // 40) for s in source(a))
    return out

if __name__ == '__main__':
    P = json.load(open(OUT / 'pages.json'))
    with mp.Pool(6) as pool: res = pool.map(one, [(a, P[num(a)]['start'], P[num(a)]['pages']) for a in ARTS], chunksize=2)
    tot = sum(r['pieces'] for r in res); lost = {r['k']: r['lost'] for r in res if r.get('lost')}
    print('articles', len(res), '| text samples', tot, 'not found', sum(map(len, lost.values())))
    print('worst:', sorted(((len(v), k, v[:6]) for k, v in lost.items()), reverse=True)[:8])
    for k in ('bad', 'off', 'blank'): print(k, [(r['k'], r[k][:4]) for r in res if r[k]][:12])
    print('pages more than 40% empty', sum(r['holes'] for r in res))
    d = fitz.open(PDF); kinds = collections.Counter(); wrong = 0
    for p in d:
        for l in p.get_links():
            kinds[l['kind']] += 1
            if l['kind'] == fitz.LINK_GOTO and not 0 <= l['page'] < len(d): wrong += 1
    toc = d.get_toc(); print('pages', len(d), '| links to pages', kinds[fitz.LINK_GOTO], 'to web', kinds[fitz.LINK_URI], 'broken', wrong, '| bookmarks', len(toc))
    marks = {t[1].split(' ')[0]: t[2] for t in toc if t[0] == 2}
    print('bookmark mismatches', [num(a) for a in ARTS if marks.get(num(a)) != P[num(a)]['start']])
