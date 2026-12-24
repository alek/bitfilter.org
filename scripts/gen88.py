# Article 7.03: Computational complexity after the 2026 proofs (December 24, 2026).
# Demonstration: scripts/demo88.py (pigeonhole and Tseitin formulas for CaDiCaL and MiniSat through python-sat,
# Gaussian elimination, Huang's matrices, crossover arithmetic), run with the git-ignored virtual environment in
# scripts/demo88_cache/venv; figures: scripts/art88.py (timeline data in scripts/gen88_fates.py); link check:
# scripts/demo88_linkcheck.py.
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

D = json.load(open(f'{ROOT}/scripts/demo88_out.json'))
exec(open(f'{ROOT}/scripts/gen88_refs.py').read())
for part in ('a', 'b', 'c', 'd', '_end'):
    exec(open(f'{ROOT}/scripts/gen88{part}.py').read())
