# Article 6.07: NeurIPS 2026, a survey for newcomers and practitioners (December 21, 2026).
# Sources: the NeurIPS 2026 virtual-site data and paper pages, the NeurIPS blog, and the papers linked throughout.
# Demonstration: scripts/demo80.py (counts, title-term trends 2024-2026, NMF topics, affiliations by site);
# abstracts of orals and spotlights: scripts/demo80_fetch.py; figures: scripts/art80.py;
# checks: scripts/demo80_arxiv.py, scripts/demo80_linkcheck.py.
import sys, os, importlib, json
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head, math, tex
ROOT = '/Users/alek/apps/bitfilter-zine'

def a(text, ref):
    if ref.startswith('http') or ref.startswith('/'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: raise ValueError(ref)
    return f'<a href="{url}">{text}</a>'

D = json.load(open(f'{ROOT}/scripts/demo80_out.json'))
exec(open(f'{ROOT}/scripts/gen80_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen80{part}.py').read())
