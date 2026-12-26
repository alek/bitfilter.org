# Article 7.06: Matrix multiplication in 2026 (December 26, 2026).
# Demonstration: scripts/demo91.py (scheme verification against the Brent equations, a flip-graph walk over GF(2),
# four C kernels in scripts/demo91_kern.c against Accelerate, the M4 GPU through torch.mps, Strassen over BLAS,
# rounding error of fast algorithms, accumulation precision, Ozaki emulation of FP64 with int8 slices, 3M complex
# multiplication, column sampling); figures: scripts/art91.py; link check: scripts/demo91_linkcheck.py.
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

D = json.load(open(f'{ROOT}/scripts/demo91_out.json'))
exec(open(f'{ROOT}/scripts/gen91_refs.py').read())
for part in ('a', 'b', 'c', 'd', '_end'):
    exec(open(f'{ROOT}/scripts/gen91{part}.py').read())
