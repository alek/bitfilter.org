# Article 6.09: where long-running agents break: pitfalls, limits and evidence-backed mitigations (December 21, 2026).
# Demonstration: scripts/demo82.py (reliability arithmetic: compounding error, verifiers, checkpoints, pass^k, voting); figures:
# scripts/art82.py; checks: scripts/demo82_abs.py (arXiv), scripts/demo82_crossref.py, scripts/demo82_linkcheck.py.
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

D = json.load(open(f'{ROOT}/scripts/demo82_out.json'))
exec(open(f'{ROOT}/scripts/gen82_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen82{part}.py').read())
