# Article 7.05: Store less, compute the rest: space, time and computation (December 26, 2026).
# Demonstration: scripts/demo90.py (literal versus program descriptions of seven objects, a Rule 30 checkpoint curve,
# Bergson's Time and Free Will coded by lzma and by GPT-2); figures: scripts/art90.py; link check:
# scripts/demo90_linkcheck.py.
import sys, os, importlib, json, math as M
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

D = json.load(open(f'{ROOT}/scripts/demo90_out.json'))
exec(open(f'{ROOT}/scripts/gen90_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen90{part}.py').read())
