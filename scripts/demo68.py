# Data for article 5.08 (the startup long tail): the public YC directory and the article's own company map.
# Reads the cached yc-oss dump (scripts/demo68_cache/yc_all.json, fetched December 17, 2026 from
# https://yc-oss.github.io/api/companies/all.json; pass --fetch to refresh) and scripts/demo68_companies.py.
# Writes scripts/demo68_out.json. Runs in about a second.
import json, os, re, sys, statistics, collections, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CACHE = f'{HERE}/demo68_cache/yc_all.json'
if '--fetch' in sys.argv:
    req = urllib.request.Request('https://yc-oss.github.io/api/companies/all.json', headers={'User-Agent': 'bitfilter-research/1.0'})
    open(CACHE, 'wb').write(urllib.request.urlopen(req, timeout=60).read())
YC = json.load(open(CACHE))
import demo68_companies as DB

def year(b):
    m = re.search(r'(20\d\d)', b or ''); return int(m.group(1)) if m else None
AI = re.compile(r'\b(AI|A\.I\.|LLMs?|GPT|agents?|agentic|machine learning|generative|copilot)\b', re.I)
US = 'United States of America'

by = collections.defaultdict(list)
for c in YC:
    y = year(c['batch'])
    if y: by[y].append(c)
years = sorted(y for y in by if 2010 <= y <= 2026)
series = {}
for y in years:
    cs = by[y]; n = len(cs)
    ind = collections.Counter(c['industry'] for c in cs)
    st = collections.Counter(c['status'] for c in cs)
    teams = [c['team_size'] for c in cs if isinstance(c.get('team_size'), int) and c['team_size'] > 0]
    series[y] = dict(
        n=n,
        industry={k: v / n for k, v in ind.items()},
        non_us=sum(1 for c in cs if US not in (c.get('regions') or [])) / n,
        ai=sum(1 for c in cs if AI.search((c.get('one_liner') or '') + ' ' + (c.get('long_description') or '')[:300])) / n,
        status={k: v / n for k, v in st.items()},
        team_median=statistics.median(teams) if teams else None,
        team_p90=sorted(teams)[int(0.9 * (len(teams) - 1))] if teams else None,
        top=sum(1 for c in cs if c.get('top_company')) / n,
        bay=sum(1 for c in cs if re.search(r'San Francisco|Bay Area|Palo Alto|Mountain View|Oakland|Berkeley|San Jose', c.get('all_locations') or '')) / n,
    )

# Countries outside the US represented in the directory since 2021, and how many companies each has.
recent = [c for c in YC if (year(c['batch']) or 0) >= 2021]
def country(c):
    loc = (c.get('all_locations') or '').split(';')[0].strip()
    return loc.split(',')[-1].strip() if loc else ''
cc = collections.Counter(country(c) for c in recent if country(c) and country(c) not in ('USA', 'Remote'))
# Team-size distribution of active companies from 2015-2022 batches (old enough to have grown).
mature = [c for c in YC if 2015 <= (year(c['batch']) or 0) <= 2022 and c['status'] == 'Active' and isinstance(c.get('team_size'), int) and c['team_size'] > 0]
ts = sorted(c['team_size'] for c in mature)
bins = [(1, 10), (11, 25), (26, 50), (51, 100), (101, 250), (251, 1000), (1001, 10**7)]
team_hist = [dict(lo=a, hi=b, n=sum(1 for t in ts if a <= t <= b)) for a, b in bins]
mature_top_share = sum(1 for c in mature if c.get('top_company')) / len(mature)

rows = DB.resolve()
m = dict(
    n=len(rows),
    fields=len({r['field'] for r in rows}),
    countries=len({r['country'] for r in rows}),
    region=collections.Counter(r['region'] for r in rows).most_common(),
    source=collections.Counter('YC directory' if r['src'] == 'yc' else DB.S[r['src']][0] for r in rows).most_common(),
    part=collections.Counter(dict((k, p) for k, _, p in DB.FIELDS)[r['field']] for r in rows).most_common(),
    yc_share=sum(r['src'] == 'yc' for r in rows) / len(rows),
    yc_team_median=statistics.median([r['team'] for r in rows if isinstance(r.get('team'), int) and r['team'] > 0]),
    dropped=len(DB.DROP) + len(DB.UNCONFIRMED),
)
# Region x part matrix for the map figure.
parts = [p for p in dict.fromkeys(p for _, _, p in DB.FIELDS)]
regions = [r for r, _ in m['region']]
fpart = dict((k, p) for k, _, p in DB.FIELDS)
mat = [[sum(1 for r in rows if r['region'] == rg and fpart[r['field']] == p) for p in parts] for rg in regions]
out = dict(series=series, years=years, countries_recent=cc.most_common(40), n_countries_recent=len(cc),
           team_hist=team_hist, mature_n=len(mature), mature_median=statistics.median(ts), mature_top_share=mature_top_share,
           yc_total=len(YC), yc_status=collections.Counter(c['status'] for c in YC).most_common(), map=m, parts=parts, regions=regions, matrix=mat)
json.dump(out, open(f'{HERE}/demo68_out.json', 'w'), indent=1)
for y in years:
    s = series[y]
    print(y, s['n'], f"nonUS {s['non_us']:.0%} AI {s['ai']:.0%} bay {s['bay']:.0%} team {s['team_median']} inactive {s['status'].get('Inactive', 0):.0%} acq {s['status'].get('Acquired', 0):.0%} B2B {s['industry'].get('B2B', 0):.0%} health {s['industry'].get('Healthcare', 0):.0%} fin {s['industry'].get('Fintech', 0):.0%} ind {s['industry'].get('Industrials', 0):.0%} cons {s['industry'].get('Consumer', 0):.0%}")
print('countries since 2021', len(cc), cc.most_common(12))
print('team hist', team_hist, 'median', out['mature_median'], 'top share', round(mature_top_share, 3))
print({k: v for k, v in m.items() if k not in ('part',)})
print(m['part'])
