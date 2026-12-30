"""Builds the PDF edition of bitfilter from the article pages in this repo.

  python3 src/build.py            whole edition -> bitfilter.pdf
  python3 src/build.py --fresh    the same, forgetting page numbers and picture order from the last build
  python3 src/build.py 7.09 0.02  drafts of single articles, in build/

Needs Google Chrome and: pip install playwright pikepdf pymupdf. Then run src/check.py. Two passes: the first finds page numbers, the second prints them.
"""
import datetime, functools, http.server, json, multiprocessing as mp, os, pathlib, re, sys, threading, time
import pikepdf
from pikepdf import Array, Dictionary, Name, OutlineItem, String

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = HERE.parent / 'build'
WORKERS = 6
SITE = 'https://bitfilter.org/'

ARTS = json.load(open(ROOT / 'scripts/articles.json'))['articles']
for a in ARTS: a['path'] = f"issues/{a['issue']}/articles/{a['number']:02}/"
ARTS.sort(key=lambda a: (a['issue'], a['number']))
num = lambda a: f"{a['issue']}.{a['number']:02}"
short = lambda a: a['title'].split(': ')[0]

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def shell(job, start):
    foot = ''
    if job['kind'] in ('article', 'contents'):
        left = f"bitfilter {num(job['a'])}" if job['kind'] == 'article' else 'bitfilter'
        mid = short(job['a']) if job['kind'] == 'article' else 'Contents'
        q = lambda s: json.dumps(s, ensure_ascii=False)
        f = 'font: 400 7.1pt "DM Mono"; vertical-align: top; padding-top: 4mm; white-space: nowrap;'
        foot = f"""@page {{ @bottom-left {{ content: {q(left + '   ' + mid)}; color: #625e55; white-space: pre; {f.replace('white-space: nowrap;', '')} }}
          @bottom-right {{ content: counter(page); color: #222524; {f} }} }}
          @page full {{ @bottom-left {{ content: none }} @bottom-right {{ content: none }} }}"""
    data = json.dumps(job).replace('</', '<\\/')
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>bitfilter</title>
<link rel="stylesheet" href="/bft/bft.css"><link rel="stylesheet" href="/{KATEX}"><link rel="stylesheet" href="/pdf/src/print.css">
<style>{foot} html {{ counter-reset: page {start - 1}; }}</style></head><body><main id="root"></main>
<script>window.JOB = {data}</script><script type="module" src="/pdf/src/print.js"></script></body></html>"""

KATEX = next((ROOT / 'dist').glob('katex-*.css')).relative_to(ROOT).as_posix()

def render(args):
    """One worker: opens Chrome once and prints its share of the jobs."""
    jobs, port, q = args
    from playwright.sync_api import sync_playwright
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        while True:
            try: key, job, start = jobs.get_nowait()
            except Exception: break
            t = time.time()
            g = b.new_page(viewport={'width': 794, 'height': 1058}); g.emulate_media(media='print')
            u = f'http://127.0.0.1:{port}/pdf/__job.html'
            html = shell(job, start)
            g.route('**/pdf/__job.html', lambda r: r.fulfill(body=html, content_type='text/html; charset=utf-8'))
            g.goto(u, timeout=20000); g.wait_for_function('window.DONE', timeout=90000)
            r = g.evaluate('window.DONE')
            if r.get('error'): raise RuntimeError(f"{key}: {r['error']}")
            f = OUT / 'parts' / f"{key.replace('.', '_')}.pdf"
            pdf = lambda: g.pdf(path=str(f), prefer_css_page_size=True, print_background=True, tagged=False, outline=False)
            pdf()
            if job['kind'] == 'article':
                if job.get('order'): g.evaluate('window.setOrder', job['order']); pdf()
                else: r['order'] = close_gaps(g, f, pdf)
            g.close()
            with pikepdf.open(f) as d: pages = len(d.pages); ids = dests(d)
            q.put((key, {'pages': pages, 'ids': {k: v[0] for k, v in ids.items()}, 'list': r.get('list', []), 'missing': r.get('missing', []), 'order': r.get('order'), 'warn': r['warn'], 'sec': round(time.time() - t, 1)}))
        b.close()
        # Playwright's own shutdown sometimes never returns, so leave as soon as the results are delivered.
        q.close(); q.join_thread(); os._exit(0)

def holes(f):
    """Empty space at the foot of each page, in points, above the running foot."""
    import fitz
    out = []
    with fitz.open(f) as d:
        for p in d:
            limit = p.rect.height - 15 * 72 / 25.4; low = 0
            for b in p.get_text('blocks', flags=0):
                if b[3] < limit + 6: low = max(low, b[3])
            out.append(limit - low)
    return out

def close_gaps(g, f, pdf):
    """Where a plate jumped to the next page and left a hole, let the next section of text go first."""
    bands = set(g.evaluate('window.bands()'))
    def look():
        h = holes(f)
        with pikepdf.open(f) as d: at = dests(d)
        first = {}
        for k, (p, x, y) in at.items():
            if k in bands and p > 0 and y > 700: first[p] = k
        return (len(h), sum(v for v in h[1:-1] if v > 90)), [k for p, k in first.items() if h[p - 1] > 90]
    best, moves = look(); order = g.evaluate('window.order()'); tried = {}
    end = time.time() + 15
    for _ in range(7):
        if time.time() > end: break
        moves = [m for m in moves if tried.get(m, 0) < 2]
        if not moves: break
        # Later pages shift when an earlier one changes, so only the first two holes are handled per round.
        go = moves[:2]
        for m in go: tried[m] = tried.get(m, 0) + 1
        if not g.evaluate('window.later', go): continue
        pdf(); score, new = look()
        if score < best: best, order, moves = score, g.evaluate('window.order()'), new
        else: g.evaluate('window.setOrder', order); moves = moves[2:]
    g.evaluate('window.setOrder', order); pdf()
    return order

def dests(d):
    """Named destinations of one Chrome PDF: name -> (page index, x, y)."""
    where = {p.objgen: i for i, p in enumerate(d.pages)}
    out = {}
    def add(k, v):
        if isinstance(v, Dictionary): v = v.D
        out[str(k).lstrip('/')] = (where[v[0].objgen], float(v[2]) if len(v) > 2 else 0, float(v[3]) if len(v) > 3 else 0)
    if '/Dests' in d.Root:
        for k, v in d.Root.Dests.items(): add(k, v)
    if '/Names' in d.Root and '/Dests' in d.Root.Names:
        for k, v in pikepdf.NameTree(d.Root.Names.Dests).items(): add(k, v)
    return out

def run(jobs, port):
    todo, q = mp.Queue(), mp.Queue()
    for j in sorted(jobs, key=lambda j: j[1]['kind'] != 'cover'): todo.put(j)
    time.sleep(0.3)
    ps = [mp.Process(target=render, args=((todo, port, q),)) for _ in range(min(WORKERS, len(jobs)))]
    for p in ps: p.start()
    out = {}
    while len(out) < len(jobs):
        try: k, r = q.get(timeout=2)
        except Exception:
            if any(p.exitcode for p in ps):  # a worker failed: stop the others, the traceback is above
                [p.terminate() for p in ps]; break
            if not any(p.is_alive() for p in ps) and q.empty(): break
            continue
        out[k] = r
        if r['warn'] or r['missing']: print(' ', k, r['pages'], 'pages', r['warn'], 'missing words', len(r['missing']), r['missing'][:12], flush=True)
    for p in ps:
        p.join(5)
        if p.is_alive(): p.terminate()
    lost = [j[0] for j in jobs if j[0] not in out]
    if lost: sys.exit(f'failed: {lost}')
    return out

def assemble(order, res, starts, out):
    pdf = pikepdf.new(); first = {}; links = []; maps = {}
    for key, job, _ in order:
        with pikepdf.open(OUT / 'parts' / f"{key.replace('.', '_')}.pdf") as src:
            base = len(pdf.pages); first[key] = base; maps[key] = dests(src)
            for i, p in enumerate(src.pages):
                for an in p.get('/Annots', []):
                    if an.get('/Subtype') != Name.Link: continue
                    rect = [round(float(x), 2) for x in an.Rect]
                    if '/A' in an and '/URI' in an.A: links.append((base + i, rect, 'uri', str(an.A.URI), key))
                    else:
                        dst = an.get('/Dest') or (an.A.get('/D') if '/A' in an else None)
                        links.append((base + i, rect, 'id', str(dst).lstrip('/'), key))
                if '/Annots' in p: del p['/Annots']
                for k in ('/StructParents', '/Tabs'):
                    if k in p: del p[k]
            pdf.pages.extend(src.pages)
    for p in pdf.pages:  # Chrome rounds the page box up; trim the unpainted sliver at the foot and right
        w, h = float(p.MediaBox[2]), float(p.MediaBox[3])
        p.MediaBox = Array([0, round(h - 793.2, 2), min(w, 594.9), h])
        if '/CropBox' in p: del p['/CropBox']
    pg = [p.obj for p in pdf.pages]
    def dest(i, x=0, y=None): return Array([pg[i], Name.XYZ, 0, y if y is not None else 794, 0]) if y is not None else Array([pg[i], Name.Fit])
    annots, bad, internal = {}, [], 0
    for i, rect, kind, target, key in links:
        d = Dictionary(Type=Name.Annot, Subtype=Name.Link, Rect=Array(rect), Border=Array([0, 0, 0]))
        m = re.match(re.escape(SITE) + r'issues/(\d+)/(?:articles/(\d+)/?)?(?:index\.html)?(?:#(.*))?$', target) if kind == 'uri' else None
        if kind == 'id':
            if target not in maps[key]: bad.append((key, target)); continue
            j, x, y = maps[key][target]; d.Dest = dest(first[key] + j, x, y + 8)
        elif m and (k := f'{m[1]}.{m[2]}' if m[2] else f'i{m[1]}') in first: d.Dest = dest(first[k]); internal += 1
        elif target == SITE: d.Dest = dest(0)
        else: d.A = Dictionary(S=Name.URI, URI=String(target))
        annots.setdefault(i, []).append(pdf.make_indirect(d))
    for i, l in annots.items(): pg[i].Annots = Array(l)
    with pdf.open_outline() as ol:
        cur = None
        for key, job, _ in order:
            if job['kind'] == 'article':
                a = job['a']; it = OutlineItem(f'{num(a)} {short(a)}', dest(first[key])); it.is_closed = True
                part, host = None, it
                for s in res[key]['list']:
                    if s['id'] not in maps[key]: bad.append((key, s['id'])); continue
                    j, x, y = maps[key][s['id']]; o = OutlineItem(s['title'], dest(first[key] + j, x, y + 8)); o.is_closed = True
                    if s['part'] != part: part, host = s['part'], (OutlineItem(s['part'], dest(first[key] + j, x, y + 8)) if s['part'] else it); host is it or (setattr(host, 'is_closed', True), it.children.append(host))
                    if host is it or s['title'] != part: host.children.append(o)
                cur.children.append(it)
            else:
                name = {'cover': 'Cover', 'contents': 'Contents', 'back': 'About this edition'}.get(job['kind']) or f"Issue {job['issue']}"
                it = OutlineItem(name, dest(first[key])); it.is_closed = True; ol.root.append(it); cur = it
    with pdf.open_metadata() as m:
        m['dc:title'] = 'bitfilter, issues 0 to 7'; m['dc:creator'] = ['Aleksandar Bradic']; m['dc:language'] = ['en-US']
        m['dc:description'] = 'An online zine about the frontiers of computation, language and cognition. PDF edition.'
    pdf.docinfo['/Title'] = 'bitfilter, issues 0 to 7'; pdf.docinfo['/Author'] = 'Aleksandar Bradic'
    pdf.Root.Lang = String('en-US'); pdf.Root.PageMode = Name.UseOutlines; pdf.Root.PageLayout = Name.SinglePage
    pdf.Root.ViewerPreferences = Dictionary(DisplayDocTitle=True)
    pdf.save(out, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    print(f'{out}: {len(pg)} pages, {out.stat().st_size / 1e6:.0f} MB, {len(links)} links ({internal} between articles), unresolved {bad[:10]}')

def main():
    pick = [x for x in sys.argv[1:] if x != '--fresh']
    (OUT / 'parts').mkdir(parents=True, exist_ok=True)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); port = srv.server_port
    if pick:
        r = run([(k, {'kind': 'article', 'a': a} if (a := next((a for a in ARTS if num(a) == k), None)) else {'kind': k.rstrip('01234567'), 'issue': int(k[-1]) if k[-1].isdigit() else 0, 'articles': ARTS, 'asof': 'today'}, 1) for k in pick], port)
        print({k: (v['pages'], v['sec']) for k, v in r.items()}); return
    t = time.time(); d = datetime.date.today(); asof = f'{d:%B} {d.day}, {d.year}'
    order = [('cover', {'kind': 'cover', 'articles': ARTS}), ('contents', {'kind': 'contents', 'articles': ARTS})]
    for i in sorted({a['issue'] for a in ARTS}):
        order.append((f'i{i}', {'kind': 'issue', 'issue': i, 'articles': ARTS}))
        order += [(num(a), {'kind': 'article', 'a': a}) for a in ARTS if a['issue'] == i]
    order.append(('back', {'kind': 'back', 'articles': ARTS, 'asof': asof}))
    order = [(k, j, 1) for k, j in order]
    known = OUT / 'pages.json'
    res = json.load(open(known)) if known.exists() and '--fresh' not in sys.argv else {}
    if {k for k, _, _ in order} == set(res): run([order[0]], port)  # page numbers from the last build; checked below
    else: res = run(order, port)
    print('pass 1', round(time.time() - t), 's', flush=True)
    for _ in range(2):
        starts, n, new = {}, 1, []
        for k, j, _s in order:
            starts[j['a']['path'] if j['kind'] == 'article' else k] = n
            j = dict(j)
            if j['kind'] == 'article': j['order'] = res[k].get('order') or j.get('order'); j['a'] = {**j['a'], 'pages': {i: n + p for i, p in res[k]['ids'].items()}}
            new.append((k, j, n)); n += res[k]['pages']
        order = [(k, {**j, 'starts': starts} if j['kind'] != 'article' else j, s) for k, j, s in new]
        again = run([o for o in order if o[1]['kind'] != 'cover'], port); again['cover'] = res['cover']
        print('pass 2', round(time.time() - t), 's', flush=True)
        same = all(again[k]['pages'] == res[k]['pages'] and again[k]['ids'] == res[k]['ids'] for k, _, _ in order)
        res = again
        if same: break
    else: print('page numbers did not settle')
    json.dump({k: {**r, 'start': s} for (k, _, s), r in ((o, res[o[0]]) for o in order)}, open(OUT / 'pages.json', 'w'))
    assemble(order, res, starts, HERE.parent / 'bitfilter.pdf')

if __name__ == '__main__': main()
