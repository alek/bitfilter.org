# Article 6.04: minor theory after Deleuze, Baudrillard, Land and Fisher, read through the Becoming Press catalog
# (December 21, 2026). Demonstrations: scripts/demo76.py (catalog, named thinkers, lineage graph, page views);
# figures: scripts/art76.py; link check: scripts/demo76_linkcheck.py.
import sys, os, importlib, json
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'

def a(text, ref):
    if ref.startswith('http') or ref.startswith('/'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: raise ValueError(ref)
    return f'<a href="{url}">{text}</a>'

D = json.load(open(f'{ROOT}/scripts/demo76_out.json'))
exec(open(f'{ROOT}/scripts/gen76_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen76{part}.py').read())
