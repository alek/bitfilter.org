# Article 4.06: New York creative computing and art-and-technology communities (December 15, 2026).
# Demonstrations: scripts/demo54.py (commit histories of creative-coding tools, OpenAlex counts, venue coordinates).
# Figures: scripts/art54.py.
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
def c(s): return f'<code>{H.escape(s)}</code>'

import json
D = json.load(open(f'{ROOT}/scripts/demo54_out.json'))
G = D['git']; OA = D['openalex']['counts']
def gy(tool, y, k='authors'): return G[tool]['by_year'].get(str(y), {}).get(k, 0)
def peak(tool, k='authors'):
    y = max(G[tool]['by_year'], key=lambda y: G[tool]['by_year'][y][k]); return y, G[tool]['by_year'][y][k]
exec(open(f'{ROOT}/scripts/gen54_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen54{part}.py').read())
