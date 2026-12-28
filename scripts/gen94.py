# Article 7.09: Reading TorchCAD from zero, the prerequisites for a differentiable implicit CAD kernel (December 28, 2026).
# The paper: T. Aebersold, G. Bräunlich, M. Fuge, "TorchCAD: A Differentiable Implicit Geometry Kernel", arXiv 2612.37246
# (December 22, 2026), read in full from its TeX source (cached in the git-ignored scripts/demo94_cache/src).
# Demonstration: scripts/demo94.py (splines, curvature, robust predicates, half-edge and Euler, CSG pseudo-distance,
# the paper's winning margin, exposure and interference metric re-implemented from its equations; TorchCAD itself was
# not installed); figures: scripts/art94.py; references: scripts/demo94_crossref.py and scripts/demo94_linkcheck.py.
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

D = json.load(open(f'{ROOT}/scripts/demo94_out.json'))
exec(open(f'{ROOT}/scripts/gen94_refs.py').read())
for part in ('a', 'b', 'c', 'd', '_end'):
    exec(open(f'{ROOT}/scripts/gen94{part}.py').read())
