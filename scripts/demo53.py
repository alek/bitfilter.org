# Demonstrations for article 4.05 (the New York AI research map): OpenAlex counts, retrieved without an email address.
# 1. AI and computer-vision works per year (primary topic in OpenAlex subfields 1702 or 1707) for New York institutions and four comparison schools.
# 2. Co-authored AI works between New York universities and the industry labs, per year.
# 3. The share of each institution's AI works that also lists an industry lab.
# Results: scripts/demo53_out.json; raw responses cached in scripts/demo53_openalex.json so reruns are free.
import json, os, time, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = f'{HERE}/demo53_openalex.json'
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
UA = 'bitfilter-demo53/1.0 (research article; no contact)'

def get(filt, group='publication_year'):
    key = f'{filt}|{group}'
    if key in cache: return cache[key]
    url = 'https://api.openalex.org/works?' + urllib.parse.urlencode({'filter': filt, 'group_by': group, 'per-page': 200})
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            d = json.load(urllib.request.urlopen(req, timeout=60)); break
        except Exception as e:
            print('retry', e); time.sleep(2 + 3 * attempt)
    else: raise SystemExit('OpenAlex failed: ' + filt)
    out = {g['key']: g['count'] for g in d['group_by']}
    cache[key] = out; json.dump(cache, open(CACHE, 'w'), indent=0); time.sleep(0.25)
    return out

AI = 'primary_topic.subfield.id:1702|1707,type:article|preprint|conference-paper'
YEARS = list(range(2010, 2026))
INST = {  # OpenAlex institution ids, looked up December 2026
 'NYU': 'I57206974', 'Columbia': 'I78577930', 'Cornell Tech': 'I4405261073', 'Cornell (all campuses)': 'I205783295',
 'CUNY': 'I174216632', 'Flatiron Institute': 'I4387153999', 'Microsoft Research NYC': 'I4401726785',
 'Bloomberg': 'I1299907687', 'IBM T. J. Watson': 'I4210114115', 'Two Sigma': 'I4210139661', 'D. E. Shaw Research': 'I2799548008',
 'Hugging Face': 'I4387154989', 'Mount Sinai (Icahn)': 'I98704320', 'NYU Langone': 'I4210086933', 'Weill Cornell': 'I4387153466',
 'Memorial Sloan Kettering': 'I1334819555', 'Stony Brook': 'I59553526', 'Princeton': 'I20089843', 'Rutgers': 'I102322142',
 'Stanford': 'I97018004', 'UC Berkeley': 'I95457486', 'MIT': 'I63966007', 'Carnegie Mellon': 'I74973139'}
LABS = {'Meta': 'I4210114444', 'Google': 'I1291425158', 'Microsoft': 'I1290206253', 'IBM T. J. Watson': 'I4210114115',
        'OpenAI': 'I4210161460', 'Anthropic': 'I4387930290', 'Google DeepMind': 'I4210090411'}
UNIS = ['NYU', 'Columbia', 'Cornell Tech', 'CUNY', 'Stanford', 'UC Berkeley', 'MIT', 'Carnegie Mellon']

out = {'retrieved': time.strftime('%B %-d, %Y'), 'filter': AI, 'years': YEARS, 'series': {}, 'pairs': {}, 'industry_share': {}}
for name, iid in INST.items():
    g = get(f'{AI},institutions.id:{iid}')
    out['series'][name] = [g.get(str(y), 0) for y in YEARS]
    print(f'{name:28s}', out['series'][name][-6:])
for u in ['NYU', 'Columbia', 'Cornell Tech', 'CUNY']:
    for lab, lid in LABS.items():
        if lid == INST.get(u): continue
        g = get(f'{AI},institutions.id:{INST[u]},institutions.id:{lid}')
        out['pairs'][f'{u}|{lab}'] = [g.get(str(y), 0) for y in YEARS]
# industry share: AI works of a university, 2021-2025, that also list Meta, Google or Microsoft
any_lab = '|'.join(LABS[k] for k in ('Meta', 'Google', 'Microsoft', 'OpenAI', 'Anthropic', 'Google DeepMind'))
for u in UNIS:
    tot = get(f'{AI},institutions.id:{INST[u]},publication_year:2021-2025', 'type')
    ind = get(f'{AI},institutions.id:{INST[u]},institutions.id:{any_lab},publication_year:2021-2025', 'type')
    T, I = sum(tot.values()), sum(ind.values())
    out['industry_share'][u] = {'total': T, 'with_industry': I, 'share': round(I / T, 4) if T else 0}
    print(f'{u:16s} 2021-25 AI works {T:6d}, with big-lab coauthor {I:5d} ({100*I/T:.1f}%)')
# growth: 2021-2025 vs 2016-2020
out['growth'] = {}
for name, s in out['series'].items():
    a, b = sum(s[6:11]), sum(s[11:16])
    out['growth'][name] = {'2016_2020': a, '2021_2025': b, 'ratio': round(b / a, 2) if a else None}
nyc = ['NYU', 'Columbia', 'Cornell Tech', 'CUNY', 'Flatiron Institute', 'Microsoft Research NYC', 'Bloomberg', 'Two Sigma', 'D. E. Shaw Research',
       'Hugging Face', 'Mount Sinai (Icahn)', 'NYU Langone', 'Weill Cornell', 'Memorial Sloan Kettering']
out['nyc_list'] = nyc
json.dump(out, open(f'{HERE}/demo53_out.json', 'w'), indent=1)
for n in INST: print(f"{n:28s} {out['growth'][n]}")
for k, v in out['pairs'].items(): print(f'{k:28s} 2014-19 {sum(v[4:10]):4d}  2020-25 {sum(v[10:16]):4d}  peak {max(v)} in {YEARS[v.index(max(v))]}')
