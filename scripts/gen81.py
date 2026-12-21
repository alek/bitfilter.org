# Article 6.08: modular learning and model composition (December 21, 2026).
# Demonstration: scripts/demo81.py (a toy mixture of experts with and without load balancing; task-vector merging); figures:
# scripts/art81.py; checks: scripts/demo81_abs.py (arXiv), scripts/demo81_crossref.py, scripts/demo81_linkcheck.py.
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

D = json.load(open(f'{ROOT}/scripts/demo81_out.json'))
exec(open(f'{ROOT}/scripts/gen81_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen81{part}.py').read())
