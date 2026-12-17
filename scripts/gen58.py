# Article 4.10: the New York avant-garde now, a map of 2022-2026 (December 15, 2026).
# Demonstration: scripts/demo58.py (venue coordinates, boroughs, clusters, lifespans). Figures: scripts/art58.py.
import sys, os, importlib, json, html as H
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

D = json.load(open(f'{ROOT}/scripts/demo58_out.json'))
NV = len(D['venues']); AB = D['active_by_borough']; NEAR = D['within_1_5km']
exec(open(f'{ROOT}/scripts/gen58_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen58{part}.py').read())
