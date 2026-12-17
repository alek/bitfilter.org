# Article 1.03, our test: Art Blocks projects (public GraphQL API, data.artblocks.io) and MoMA's collection
# (github.com/MuseumofModernArt/collection, Artworks.csv). Usage: python3 art15_data.py ab_full.json Artworks.csv out.json
# ab_full.json: every projects_metadata row with name, artist_name, start_datetime, first_token_minted_at,
# invocations, max_invocations, vertical_name, script_type_and_version, chain_id, is_artblocks, script.
import json, sys, re, collections, statistics as st, csv
AB, MOMA, OUT = sys.argv[1:4]
P = json.load(open(AB))
for p in P: p['yr'] = int((p['start_datetime'] or p['first_token_minted_at'])[:4])
yrs = sorted({p['yr'] for p in P})
lib = lambda p: (p['script_type_and_version'] or 'none').split('@')[0]
out = {'n': len(P), 'years': []}
for y in yrs:
    ps = [p for p in P if p['yr'] == y]
    sl = [len(p['script']) for p in ps if p['script']]
    libs = collections.Counter(lib(p) for p in ps)
    out['years'].append(dict(y=y, projects=len(ps), tokens=sum(p['invocations'] or 0 for p in ps),
        soldout=sum(1 for p in ps if p['max_invocations'] and p['invocations'] >= p['max_invocations']) / len(ps),
        script_kb=st.median(sl) / 1000, script_kb_p90=sorted(sl)[int(.9 * (len(sl) - 1))] / 1000,
        edition=st.median(p['max_invocations'] for p in ps if p['max_invocations']),
        p5=libs['p5'] / len(ps), js=libs['js'] / len(ps), three=libs['three'] / len(ps),
        studio=sum(p['vertical_name'] == 'studio' for p in ps) / len(ps),
        curated=sum(p['vertical_name'] == 'curated' for p in ps), l2=sum(p['chain_id'] != 1 for p in ps) / len(ps),
        artists=len({p['artist_name'] for p in ps})))
out['libs'] = collections.Counter(lib(p) for p in P).most_common(8)
# Artists who launched in 2021 and again in 2025 or 2026.
first = collections.defaultdict(set)
for p in P: first[p['artist_name']].add(p['yr'])
out['artists_total'] = len(first)
out['artists_2021_back'] = sum(1 for a, ys in first.items() if 2021 in ys and (2025 in ys or 2026 in ys))
out['artists_2021'] = sum(1 for a, ys in first.items() if 2021 in ys)

# MoMA: acquisitions by year, and works whose medium names AI, blockchain or generative code.
rows = list(csv.DictReader(open(MOMA, encoding='utf-8-sig')))
def yr(r):
    m = re.match(r'(\d{4})', r['DateAcquired'] or ''); return int(m.group(1)) if m else None
K = {'ai': r'artificial intelligence|machine learning|machine-learning|neural network|\bgan\b|generative adversarial|diffusion model|stable diffusion|midjourney|dall-e|large language model',
     'chain': r'non-fungible|\bnft\b|blockchain|on-?chain|ethereum|tezos|smart contract',
     'code': r'software|generative|algorithm|javascript|\bcode\b|processing|p5\.js'}
out['moma_total'] = len(rows); out['moma_last'] = max(filter(None, map(yr, rows)))
out['moma_by_year'] = {y: sum(1 for r in rows if yr(r) == y) for y in range(2015, out['moma_last'] + 1)}
for k, pat in K.items():
    hit = [r for r in rows if re.search(pat, (r['Medium'] or '').lower())]
    out[f'moma_{k}'] = {y: sum(1 for r in hit if yr(r) == y) for y in range(2015, out['moma_last'] + 1)}
    out[f'moma_{k}_all'] = len(hit)
    out[f'moma_{k}_list'] = sorted({(r['Artist'], r['Title'][:60], yr(r)) for r in hit if (yr(r) or 0) >= 2015}, key=lambda x: (x[2] or 0))
json.dump(out, open(OUT, 'w'), indent=1, default=str)
print(json.dumps({k: v for k, v in out.items() if not k.endswith('_list')}, default=str)[:3000])
for k in ('ai', 'chain'): print(k, out[f'moma_{k}_list'])
