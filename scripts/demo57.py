# Scholarly attention to William Gibson's work, for article 4.09.
# python3 scripts/demo57.py -> scripts/demo57_out.json. Counts works per publication year in the OpenAlex index
# whose title or abstract matches each query (about 7 requests; cached in scripts/demo57_openalex.json).
import json, os, time, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = f'{HERE}/demo57_openalex.json'
TERMS = {
    'cyberpunk': 'cyberpunk',
    'Gibson + Neuromancer': 'gibson,title_and_abstract.search:neuromancer',
    'Gibson + Pattern Recognition': 'gibson,title_and_abstract.search:%22pattern%20recognition%22,title_and_abstract.search:cayce',
    'Gibson + Peripheral/Agency': 'gibson,title_and_abstract.search:jackpot|peripheral%20stub|klept',
    'Gibson + Bridge trilogy': '%22virtual%20light%22|idoru|%22all%20tomorrow%27s%20parties%22,title_and_abstract.search:gibson',
    'Gibson + Burroughs': 'gibson,title_and_abstract.search:burroughs,title_and_abstract.search:cyberpunk|neuromancer',
    'Jameson + cognitive mapping': '%22cognitive%20mapping%22,title_and_abstract.search:jameson',
}
def oa(filt):
    u = 'https://api.openalex.org/works?group_by=publication_year&filter=title_and_abstract.search:' + filt + ',publication_year:1984-2025'
    for t in range(8):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'bitfilter-demo57'}), timeout=30))
            return {int(g['key']): g['count'] for g in d['group_by']}
        except Exception as e:
            print('retry', t, e, flush=True); time.sleep(20 * (t + 1))
    raise SystemExit('OpenAlex unavailable: ' + u)
C = json.load(open(CACHE)) if os.path.exists(CACHE) else {'retrieved': time.strftime('%Y-%m-%d'), 'terms': {}}
for lab, q in TERMS.items():
    if lab not in C['terms']:
        C['terms'][lab] = oa(q); json.dump(C, open(CACHE, 'w'), indent=1); time.sleep(2)
def win(d, a, b): return sum(v for k, v in d.items() if a <= int(k) <= b)
W = [(1984, 1994), (1995, 2004), (2005, 2014), (2015, 2025)]
C['summary'] = {lab: {f'{a}-{b}': win(d, a, b) for a, b in W} for lab, d in C['terms'].items()}
json.dump(C, open(f'{HERE}/demo57_out.json', 'w'), indent=1)
for lab, s in C['summary'].items(): print(f'{lab:32s}', s)
