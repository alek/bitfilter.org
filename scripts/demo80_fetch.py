# Downloads the NeurIPS 2026 virtual-site page (title, abstract) for every oral and spotlight paper, politely
# (one request at a time, 0.3 s apart, cached); extra paper ids can be given as arguments. Usage: python3 -I scripts/demo80_fetch.py
import json, os, re, time, html, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo80_cache'
os.makedirs(f'{C}/pages', exist_ok=True)
D = json.load(open(f'{C}/neurips-2026.json'))['results']
extra = set(sys.argv[1:])
sel = [x for x in D if x['eventtype'] == 'Poster' and ((x.get('decision') or '').lower() in ('accept (oral)', 'accept (spotlight)') or str(x['id']) in extra)]
print(len(sel), flush=True)
out = {}
if os.path.exists(f'{C}/abstracts.json'): out = json.load(open(f'{C}/abstracts.json'))
for i, x in enumerate(sel):
    k = str(x['id'])
    if k in out: continue
    f = f'{C}/pages/{k}.html'
    if not os.path.exists(f):
        # curl, because urllib was an order of magnitude slower against this server.
        r = subprocess.run(['curl', '-sL', '--max-time', '30', '-A', 'Mozilla/5.0 (bitfilter research; cached, one request at a time)', '-o', f, 'https://neurips.cc' + x['virtualsite_url']])
        if r.returncode or not os.path.getsize(f): print('fail', k, flush=True); os.path.exists(f) and os.remove(f); time.sleep(2); continue
        time.sleep(0.3)
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'class="abstract-text-inner">(.*?)</div>', s, re.S)
    ab = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))).strip() if m else ''
    out[k] = {'title': x['name'], 'decision': x['decision'], 'session': x['session'], 'topic': x.get('topic'), 'openreview': x.get('paper_url'), 'abstract': ab}
    if i % 50 == 0: json.dump(out, open(f'{C}/abstracts.json', 'w')); print(i, flush=True)
json.dump(out, open(f'{C}/abstracts.json', 'w'))
print('done', len(out), sum(1 for v in out.values() if v['abstract']))
