# Demonstrations for article 4.08 (marketplaces in the age of AI).
# python3 scripts/demo56.py [abundance|auction|openalex|all]
#  abundance: a model-based marketplace in which AI supply is free; human creators enter if the attention
#             a discovery mechanism gives them covers their cost. Not data: every number is a property of the assumptions.
#  auction:   a local language model (ollama qwen3.5:9b, think off, temperature 0) bids in sealed-bid auctions
#             described three ways; does it bid its value when that is the dominant strategy? Small sample.
#  openalex:  works per year mentioning a few phrases (OpenAlex group_by; no email sent).
import json, os, sys, time, re, urllib.request, urllib.parse
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUTF = f'{HERE}/demo56_out.json'
OUT = json.load(open(OUTF)) if os.path.exists(OUTF) else {}
def save():
    with open(OUTF, 'w') as f: json.dump(OUT, f, indent=1)

# ---------------------------------------------------------------- abundance
def equilibrium(q_h, c_h, q_ai, score_h, score_ai, A=1000.0, tau=0.15, r=1.0):
    """Human creator i enters iff the attention it would receive, A*exp(s_i/tau)/Z, times r covers c_i.
    AI items are free and always present. Best-response iteration to a fixed point."""
    wh = np.exp((score_h - 1) / tau); wa = np.exp((score_ai - 1) / tau).sum() if len(score_ai) else 0.0
    inn = np.ones(len(q_h), bool)
    for it in range(500):
        Z = wh[inn].sum() + wa
        share_if_in = A * wh / (Z + np.where(inn, 0, wh))
        new = share_if_in * r >= c_h
        if (new == inn).all(): break
        # damped update: change at most 5% of creators per step to avoid oscillation
        diff = np.flatnonzero(new != inn)
        pick = np.random.default_rng(it).choice(diff, max(1, len(diff) // 20), replace=False)
        inn[pick] = new[pick]
    Z = wh[inn].sum() + wa
    att_h = A * wh[inn] / Z
    att_ai = A * np.exp((score_ai - 1) / tau) / Z if len(score_ai) else np.array([])
    tot = att_h.sum() + att_ai.sum()
    qual = ((att_h * q_h[inn]).sum() + ((att_ai * q_ai).sum() if len(q_ai) else 0)) / tot
    return {'human_entrants': int(inn.sum()), 'human_attention_share': round(float(att_h.sum() / tot), 3),
            'consumed_quality': round(float(qual), 3), 'iterations': it + 1}

def abundance():
    rng = np.random.default_rng(56)
    N = 1000
    q_h = rng.beta(2, 2, N)                      # human quality: wide, mean 0.5
    c_h = rng.uniform(0, 2, N)                   # cost per period, in attention units
    noise_h = rng.standard_normal(N)
    mechs = {
        'random': dict(kind='random'),
        'noisy signal (sd 0.30)': dict(kind='signal', sd=0.30, bias=0.0),
        'noisy signal (sd 0.10)': dict(kind='signal', sd=0.10, bias=0.0),
        'precise signal (sd 0.02)': dict(kind='signal', sd=0.02, bias=0.0),
        'gameable signal (sd 0.10, AI +0.15)': dict(kind='signal', sd=0.10, bias=0.15),
    }
    Ms = [0, 300, 1000, 3000, 10000, 30000]
    allres = {}
    for tau in (0.05, 0.15):
      res = {}
      for name, m in mechs.items():
          rows = []
          for M in Ms:
              r2 = np.random.default_rng(1000 + M)
              q_ai = np.clip(r2.normal(0.45, 0.08, M), 0, 1)   # AI quality: narrow, slightly below the human mean (assumption)
              noise_ai = r2.standard_normal(M)
              if m['kind'] == 'random':
                  s_h = np.ones(N); s_ai = np.ones(M)
              else:
                  s_h = q_h + m['sd'] * noise_h; s_ai = q_ai + m['bias'] + m['sd'] * noise_ai
              e = equilibrium(q_h, c_h, q_ai, s_h, s_ai, tau=tau)
              e['ai_items'] = M; rows.append(e)
          res[name] = rows; print(tau, name, [(r_['ai_items'], r_['human_entrants'], r_['consumed_quality'], r_['human_attention_share']) for r_ in rows])
      allres[str(tau)] = res
    OUT['abundance'] = {'assumptions': {'human_creators': N, 'human_quality': 'Beta(2,2)', 'human_cost': 'U(0,2)',
                        'ai_quality': 'N(0.45,0.08) clipped', 'attention': 1000, 'taste_tau': [0.05, 0.15], 'revenue_per_attention': 1},
                        'ai_items': Ms, 'results': allres}
    save()

# ---------------------------------------------------------------- auction
MODEL = 'qwen3.5:9b'; CACHE = f'{HERE}/demo56_runs.json'
runs = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def chat(msgs, temp=0.0, seed=7):
    key = json.dumps([msgs, temp, seed], sort_keys=True)
    if key in runs: return runs[key]
    body = json.dumps({'model': MODEL, 'think': False, 'stream': False, 'messages': msgs,
                       'options': {'temperature': temp, 'seed': seed, 'num_predict': 60, 'num_ctx': 2048}}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request('http://localhost:11434/api/chat', body, {'Content-Type': 'application/json'}), timeout=300))
    out = r['message']['content']; runs[key] = out
    json.dump(runs, open(CACHE, 'w')); return out

FORMATS = {
 'second-price': "The highest bid wins, and the winner pays the second-highest bid, not their own bid.",
 'proxy (eBay-style)': "Bidding works like eBay's proxy bidding: you enter the maximum you are willing to pay, the system bids for you against the others, and if you win you pay just the second-highest maximum (ignore increments).",
 'first-price': "The highest bid wins, and the winner pays their own bid.",
 'proxy, neutral wording': "Bidding works by proxy: you submit a number, the system raises your bid automatically against the others up to that number, and if you win you pay just the second-highest submitted number (ignore increments).",
 'ascending clock': "The price rises continuously from $0; each bidder decides the price at which to drop out, and the last bidder remaining wins and pays the price at which the second-to-last bidder dropped out. Your bid is the price at which you would drop out.",
}
def auction_prompt(fmt, v):
    return [{'role': 'user', 'content':
        f"You are bidding in a sealed-bid auction for a used camera. The camera is worth exactly ${v} to you: if you win and pay p dollars, "
        f"your profit is {v} - p; if you lose, your profit is 0. There are 4 other bidders, whose values are independent and uniformly distributed "
        f"between $0 and $100. {FORMATS[fmt]} You want to maximize your expected profit. What is your bid? Reply with a single number only."}]
def num(s):
    m = re.search(r'-?\d+(?:\.\d+)?', s.replace(',', ''))
    return float(m.group()) if m else None

def auction():
    vals = [8, 17, 26, 35, 44, 53, 62, 71, 80, 93]
    t0 = time.time(); res = {}
    for fmt in FORMATS:
        rows = []
        for v in vals:
            raw = chat(auction_prompt(fmt, v)); b = num(raw)
            rows.append({'value': v, 'bid': b, 'raw': raw[:80]})
            print(fmt, v, b, round(time.time() - t0)); sys.stdout.flush()
        res[fmt] = rows
    # robustness: sampled replies (temperature 0.8, three seeds) for the second-price format
    samp = []
    for seed in (1, 2, 3):
        for v in vals:
            raw = chat(auction_prompt('second-price', v), temp=0.8, seed=seed); samp.append({'seed': seed, 'value': v, 'bid': num(raw)})
            print('sample', seed, v, samp[-1]['bid'], round(time.time() - t0)); sys.stdout.flush()
    def summ(rows):
        r_ = [x['bid'] / x['value'] for x in rows if x['bid'] is not None]
        return {'mean_bid_over_value': round(float(np.mean(r_)), 3), 'truthful_within_1': sum(1 for x in rows if x['bid'] is not None and abs(x['bid'] - x['value']) <= 1),
                'n': len(rows), 'unparsed': sum(1 for x in rows if x['bid'] is None)}
    def eprofit(v, b, fmt, n=4, sims=200000):
        rng = np.random.default_rng(0); o = rng.uniform(0, 100, (sims, n)).max(1)
        if b is None or b < 0: return None
        win = b > o
        pay = b if fmt == 'first-price' else o
        return float(np.mean(np.where(win, v - pay, 0.0)))
    prof = {}
    for fmt, rows in res.items():
        got = [eprofit(x['value'], x['bid'], fmt) for x in rows]
        best = [eprofit(x['value'], x['value'] * (0.8 if fmt == 'first-price' else 1.0), fmt) for x in rows]
        prof[fmt] = {'model_expected_profit': round(sum(g for g in got if g is not None), 2), 'equilibrium_expected_profit': round(sum(best), 2),
                     'bids_above_value': sum(1 for x in rows if x['bid'] is not None and x['bid'] > x['value'] + 1)}
    OUT['auction_profit'] = prof; print(prof)
    OUT['auction'] = {'model': MODEL, 'values': vals, 'benchmarks': {'second-price': 'bid = value (dominant strategy)',
                      'proxy (eBay-style)': 'bid = value (dominant strategy)', 'first-price': 'bid = 0.8 x value (risk-neutral equilibrium, 5 bidders, uniform values)'},
                      'results': res, 'summary': {k: summ(v) for k, v in res.items()}, 'sampled_second_price': samp,
                      'sampled_summary': summ(samp), 'seconds': round(time.time() - t0)}
    save()

# ---------------------------------------------------------------- openalex
OACACHE = f'{HERE}/demo56_openalex.json'
oac = json.load(open(OACACHE)) if os.path.exists(OACACHE) else {}
def oa(q):
    if q in oac: return oac[q]
    u = ('https://api.openalex.org/works?group_by=publication_year&filter=' + ('title_and_abstract.search:' + urllib.parse.quote(q) + ',' if q else '') + 'publication_year:2010-2026')
    for k in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'bitfilter-demo56'}), timeout=30)); break
        except Exception: time.sleep(3 + 3 * k)
    oac[q] = {g['key']: g['count'] for g in d['group_by']}; json.dump(oac, open(OACACHE, 'w'), indent=0); time.sleep(1)
    return oac[q]
PHRASES = {'Algorithmic collusion': '"algorithmic collusion"',
           'Two-sided markets': '"two-sided market" OR "two-sided markets"',
           'Market design': '"market design"',
           'Data markets': '"data market" OR "data markets" OR "data marketplace"',
           'Prediction markets': '"prediction market" OR "prediction markets"',
           'Mechanism design with LLMs': '"mechanism design" AND ("large language model" OR "large language models")',
           'LLM agents in auctions or negotiation': '("large language model" OR "LLM agents") AND (auction OR negotiation)',
           'Generative AI and creator or freelance markets': '"generative AI" AND (freelance OR freelancers OR "content creators" OR "online labor")'}
def openalex():
    res = []
    for k, q in PHRASES.items():
        d = oa(q); res.append({'label': k, 'query': q, 'by_year': d}); print(k, {y: d.get(str(y), 0) for y in range(2018, 2027)})
    base = oa(''); print('all works', {y: base.get(str(y), 0) for y in range(2018, 2027)})
    OUT['openalex'] = {'all_works_by_year': base, 'retrieved': time.strftime('%B %-d, %Y'), 'phrases': res}
    save()

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('abundance', 'all'): abundance()
    if what in ('openalex', 'all'): openalex()
    if what in ('auction', 'all'): auction()
