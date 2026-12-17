# Article 5.10: Bklyn Sounds read whole, a venue map and meta-analysis of the scene (December 17, 2026).
# Data: scripts/demo70_fetch.py (archive, cached and gitignored), scripts/demo70.py (extraction and statistics),
# scripts/demo70_geo.py (geocoding); figures scripts/art70.py.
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
def ds(text, slug): return a(text, 'https://dadastrain.substack.com/p/' + slug)

import json
D = json.load(open(f'{ROOT}/scripts/demo70_out.json'))
G = json.load(open(f'{ROOT}/scripts/demo70_geo/venues_geo.json'))
C, BY = D['corpus'], D['by_year']
def pct(x): return f'{100 * x:.0f}%'
exec(open(f'{ROOT}/scripts/gen70_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen70{part}.py').read())
