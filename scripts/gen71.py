# Article 5.11: searching a petabyte of source code on a budget (December 18, 2026).
# Data: scripts/demo71.py (measurements on three Python standard libraries; writes demo71_out.json); figures scripts/art71.py.
import sys, os, importlib, math, json
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head, tex, texd, math as mathsheet
ROOT = '/Users/alek/apps/bitfilter-zine'

def a(text, ref):
    if ref.startswith('http') or ref.startswith('/'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'

D = json.load(open(f'{ROOT}/scripts/demo71_out.json'))
C, DD, CO, TG, FI, RO = D['corpus'], D['dedup'], D['compression'], D['trigram'], D['filters'], D['routing']
def mb(x): return f'{x / 1e6:.1f} MB'
def pct(x, d=0): return f'{100 * x:.{d}f}%'
def ratio(raw, comp): return f'{raw / comp:.1f}×'
def beta(row):
    (s1, n1), (s2, n2) = row['points'][-2], row['points'][-1]
    return math.log(n2 / n1) / math.log(s2 / s1)
HEAPS = {r['n']: r for r in D['heaps']}
BETA = {n: beta(r) for n, r in HEAPS.items()}
VAR = {(v['shards'], v['n']): v for v in RO['variants']}
BL = {r['bpk']: r for r in FI['bloom']}
XO = FI['xor']
XO8 = XO.get('8') or XO.get(8); XO16 = XO.get('16') or XO.get(16)

exec(open(f'{ROOT}/scripts/gen71_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen71{part}.py').read())
