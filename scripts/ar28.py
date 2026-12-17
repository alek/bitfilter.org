# Experiments for article 1.12 (internet and new media art).
#   A. Model collapse, in miniature: a distribution over 1,000 "styles" with a long tail (Zipf) is sampled, re-estimated
#      from its own samples, and sampled again, for 30 generations, with 0%, 10% or 30% fresh human-made work mixed in
#      each generation. We track how many styles survive and the entropy of the distribution.
#   B. How the art web treats machines: for a fixed list of 53 art-world sites (institutions, festivals, markets, press,
#      platforms, creative-coding tools), one plain request to the front page, identified as a script, and one to
#      robots.txt, checking which AI crawlers are barred from the whole site. No disguised headers, no retries.
# Writes scripts/ar_data.json.
import json, os, re, sys, time, urllib.request, urllib.error, concurrent.futures as cf
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
S = '/private/tmp/claude-501/-Users-alek-apps-bitfilter-zine/a2792fa4-57e1-4754-8710-9ae4565caaa5/scratchpad/art28'
t0 = time.time()

# ---------- A ----------
K = 1000; N = 10_000; GENS = 30
w0 = 1 / np.arange(1, K + 1) ** 1.1; w0 /= w0.sum()
def entropy(p): p = p[p > 0]; return float(-(p * np.log2(p)).sum())
Ares = []
for fresh in [0.0, 0.1, 0.3]:
    for seed in range(5):
        rng = np.random.default_rng(seed)
        p = w0.copy(); traj = []
        for g in range(GENS + 1):
            traj.append({'gen': g, 'styles': int((p > 0).sum()), 'entropy': entropy(p), 'tail_mass': float(p[100:].sum())})
            n_h = int(round(fresh * N)); n_m = N - n_h
            counts = rng.multinomial(n_m, p) + (rng.multinomial(n_h, w0) if n_h else 0)
            p = counts / counts.sum()
        Ares.append({'fresh': fresh, 'seed': seed, 'traj': traj})
summary = {}
for fresh in [0.0, 0.1, 0.3]:
    runs = [r['traj'] for r in Ares if r['fresh'] == fresh]
    summary[str(fresh)] = [{'gen': g, 'styles': float(np.mean([t[g]['styles'] for t in runs])), 'entropy': float(np.mean([t[g]['entropy'] for t in runs])),
                            'tail_mass': float(np.mean([t[g]['tail_mass'] for t in runs]))} for g in range(GENS + 1)]
print('A', {k: (v[0]['styles'], v[10]['styles'], v[30]['styles']) for k, v in summary.items()}, 'entropy0', summary['0.0'][0]['entropy'])

# ---------- B ----------
# A fixed list of art-world sites chosen before measuring: institutions, festivals, markets, press, platforms, tools.
SITES = {
 'institution': ['rhizome.org', 'www.moma.org', 'whitney.org', 'www.guggenheim.org', 'www.tate.org.uk', 'www.serpentinegalleries.org', 'www.newmuseum.org',
                 'www.lacma.org', 'www.centrepompidou.fr', 'jeudepaume.org', 'hammer.ucla.edu', 'eyebeam.org', 'www.vam.ac.uk', 'www.acmi.net.au'],
 'festival': ['ars.electronica.art', 'transmediale.de', 'www.isea-international.org', 'lumenprize.org', 'algorave.com'],
 'market': ['www.christies.com', 'www.sothebys.com', 'www.artblocks.io', 'opensea.io', 'superrare.com', 'objkt.com', 'foundation.app', 'www.artbasel.com'],
 'press': ['www.theartnewspaper.com', 'www.artnews.com', 'news.artnet.com', 'hyperallergic.com', 'www.frieze.com', 'www.e-flux.com', 'www.artforum.com', 'www.rightclicksave.com'],
 'platform': ['neocities.org', 'www.are.na', 'www.deviantart.com', 'www.artstation.com', 'cara.app', 'itch.io', 'www.newgrounds.com', 'bsky.app', 'archive.org'],
 'tool': ['p5js.org', 'processing.org', 'openprocessing.org', 'www.shadertoy.com', 'hydra.ojack.xyz', 'strudel.cc', 'tidalcycles.org', 'ruffle.rs', 'webrecorder.net'],
}
AI_BOTS = ['GPTBot', 'ClaudeBot', 'CCBot', 'Google-Extended', 'Bytespider', 'PerplexityBot', 'anthropic-ai', 'Applebot-Extended', 'meta-externalagent']
UA = {'User-Agent': 'bitfilter-research/1.0 (one request per page; contact via bitfilter.org)'}
def fetch(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25)
        return r.status, r.read(400_000).decode('utf-8', 'ignore')
    except urllib.error.HTTPError as e: return e.code, ''
    except Exception as e: return 0, ''
def robots_blocks(txt):
    """AI bots disallowed from the whole site ('Disallow: /') in their own group (or by a '*' group with Disallow: /)."""
    blocked = set(); groups = []; cur = None
    for line in txt.splitlines():
        line = line.split('#')[0].strip()
        if not line or ':' not in line: continue
        k, v = [x.strip() for x in line.split(':', 1)]; k = k.lower()
        if k == 'user-agent':
            if cur is None or cur['rules']: cur = {'agents': [], 'rules': []}; groups.append(cur)
            cur['agents'].append(v.lower())
        elif k in ('disallow', 'allow') and cur is not None: cur['rules'].append((k, v))
    for g in groups:
        full = any(k == 'disallow' and v == '/' for k, v in g['rules']) and not any(k == 'allow' and v == '/' for k, v in g['rules'])
        if not full: continue
        for b in AI_BOTS:
            if b.lower() in g['agents'] or '*' in g['agents']: blocked.add(b)
    star_all = any('*' in g['agents'] and any(k == 'disallow' and v == '/' for k, v in g['rules']) for g in groups)
    return sorted(blocked), star_all
def probe(item):
    cat, host = item
    hs, body = fetch(f'https://{host}/')
    challenge = bool(re.search(r'(cf-chl|challenge-platform|Just a moment|anubis|captcha|Enable JavaScript and cookies)', body, re.I))
    rs, rtxt = fetch(f'https://{host}/robots.txt')
    blocked, star_all = robots_blocks(rtxt) if rs == 200 else ([], False)
    return {'category': cat, 'host': host, 'home_status': hs, 'challenge_page': challenge, 'robots_status': rs, 'ai_blocked': blocked, 'blocks_everyone': star_all}
items = [(c, h) for c, hs in SITES.items() for h in hs]
with cf.ThreadPoolExecutor(6) as ex: res = list(ex.map(probe, items))
for r in res: print(r['category'], r['host'], r['home_status'], 'challenge' if r['challenge_page'] else '', r['robots_status'], len(r['ai_blocked']), r['ai_blocked'][:4])
json.dump({'A': summary, 'A_params': {'styles': K, 'samples': N, 'generations': GENS, 'zipf': 1.1, 'seeds': 5},
           'B': {'sites': res, 'bots': AI_BOTS},
           'seconds': time.time() - t0}, open(f'{HERE}/ar_data.json', 'w'), indent=1)
