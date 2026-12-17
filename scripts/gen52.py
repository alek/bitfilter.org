# Article 4.04: post-internet art (December 15, 2026).
# Demonstrations: scripts/demo52.py (OpenAlex counts, co-occurrence with AI, circulation-as-erosion experiment).
# Figures: scripts/art52.py.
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
D = json.load(open(f'{ROOT}/scripts/demo52_out.json'))
C = {c['phrase']: c for c in D['counts']['phrases']}
E = D['erosion']; ER = {r['gen']: r for r in E['rows']}
CO = D['cooccurrence']
exec(open(f'{ROOT}/scripts/gen52_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen52{part}.py').read())
