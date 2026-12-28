# Article 7.08: Where AI can move the physical sciences (December 28, 2026).
# Scope: materials (inorganic, solid state), physics, weather and climate, Earth and sky, mathematics in brief,
# simulation and engineering, automation and agents; biology, chemistry and medicine are excluded.
# Demonstrations: scripts/demo93.py (Fourier neural operator versus a spectral solver on Burgers' equation; Kepler's
# third law from the NASA Exoplanet Archive) and scripts/demo93_fv.py (CFL-tuned and finite-volume baselines);
# figures: scripts/art93.py; link check: scripts/demo93_linkcheck.py.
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

D = json.load(open(f'{ROOT}/scripts/demo93_out.json'))
exec(open(f'{ROOT}/scripts/gen93_refs.py').read())
for part in ('a', 'b', 'c', 'd', '_end'):
    exec(open(f'{ROOT}/scripts/gen93{part}.py').read())
