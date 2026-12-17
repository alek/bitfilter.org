# Article 4.07: experimental electronic music from Autechre and Tomato to the global club (December 15, 2026).
# Demonstration: scripts/demo55.py (an original generative piece made from Euclidean rhythms, a drifting Markov melody and grains).
# Figures: scripts/art55.py.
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
D = json.load(open(f'{ROOT}/scripts/demo55_out.json'))
exec(open(f'{ROOT}/scripts/gen55_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen55{part}.py').read())
