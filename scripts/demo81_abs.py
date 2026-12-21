# Fetches arXiv titles, dates, authors and abstracts for article 6.08 (and checks the identifiers); cached in demo81_cache/.
import sys, os, re, json, time, html, urllib.request
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo81_cache')
p = f'{C}/arxiv.json'; out = json.load(open(p)) if os.path.exists(p) else {}
ids = [i for a in sys.argv[1:] for i in a.split()]
show = '--quiet' not in ids; ids = [i for i in ids if not i.startswith('--')]
todo = [i for i in dict.fromkeys(ids) if i not in out]
for k in range(0, len(todo), 40):
    url = 'http://export.arxiv.org/api/query?max_results=100&id_list=' + ','.join(todo[k:k+40])
    for attempt in range(6):
        try:
            x = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-research-demo/1.0'}), timeout=90).read().decode(); break
        except Exception as err:
            print('retry', attempt, err, file=sys.stderr); time.sleep(20 * (attempt + 1))
    for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
        m = re.search(r'<id>http://arxiv.org/abs/([^<]+?)(v\d+)?</id>', e)
        if not m: continue
        cl = lambda s: re.sub(r'\s+', ' ', html.unescape(s)).strip()
        out[m.group(1)] = {'title': cl(re.search(r'<title>(.*?)</title>', e, re.S).group(1)),
            'date': re.search(r'<published>(\d{4}-\d\d-\d\d)', e).group(1),
            'authors': [cl(a) for a in re.findall(r'<name>(.*?)</name>', e)],
            'abstract': cl(re.search(r'<summary>(.*?)</summary>', e, re.S).group(1))}
    json.dump(out, open(p, 'w'), indent=1); time.sleep(3)
for i in ids:
    r = out.get(i)
    if not r: print(i, 'MISSING'); continue
    if show: print(f"\n## {i} {r['date']} {', '.join(r['authors'][:3])}{' et al.' if len(r['authors'])>3 else ''}\n{r['title']}\n{r['abstract']}")
    else: print(i, '|', r['title'][:100])
