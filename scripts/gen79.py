# Article 6.06: models that do not generate: JEPA, typed judgment models (Jev) and other alternatives (December 21, 2026).
# Demonstration: scripts/demo79.py (JEPA against masked reconstruction on synthetic data, and collapse); figures:
# scripts/art79.py; checks: scripts/demo79_abs.py (arXiv), scripts/demo79_crossref.py, scripts/demo79_linkcheck.py.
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

D = json.load(open(f'{ROOT}/scripts/demo79_out.json'))
exec(open(f'{ROOT}/scripts/gen79_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen79{part}.py').read())
