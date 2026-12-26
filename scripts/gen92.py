# Article 7.07: GPU security in 2026 (December 26, 2026).
# Demonstration: scripts/demo92.py (GPU-stack entries in CISA's KEV catalog, GPU-related CVEs from the NVD API, and
# the cost of zero-filling, bounds checks and threadgroup-memory zeroing on the Apple M4 GPU through torch.mps);
# figures: scripts/art92.py; abstracts and source checks: scripts/demo92_abs.py, demo92_search.py, demo92_text.py;
# link check: scripts/demo92_linkcheck.py.
import sys, os, importlib, json, statistics as st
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

D = json.load(open(f'{ROOT}/scripts/demo92_out.json'))
exec(open(f'{ROOT}/scripts/gen92_refs.py').read())
for part in ('a', 'b', 'c', 'd', '_end'):
    exec(open(f'{ROOT}/scripts/gen92{part}.py').read())
