# Article 4.05: a map of frontier AI research in New York (December 15, 2026).
# Demonstration: scripts/demo53.py (OpenAlex publication and co-authorship counts). Figures: scripts/art53.py.
import sys, os, importlib, html as H
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head, tex, texd, math
ROOT = '/Users/alek/apps/bitfilter-zine'

def a(text, ref):
    if ref.startswith('http') or ref.startswith('/'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'

import json
D = json.load(open(f'{ROOT}/scripts/demo53_out.json'))
S, G, PR, IS = D['series'], D['growth'], D['pairs'], D['industry_share']
def tot(name, y0, y1): return sum(v for y, v in zip(D['years'], S[name]) if y0 <= y <= y1)
def ptot(key, y0, y1): return sum(v for y, v in zip(D['years'], PR[key]) if y0 <= y <= y1)
exec(open(f'{ROOT}/scripts/gen53_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen53{part}.py').read())
