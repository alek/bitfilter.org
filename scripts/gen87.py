# Article 7.02: WebAssembly from the inside (December 24, 2026).
# Demonstration: scripts/demo87.py (the proposals repository's history, the Community Group's meeting notes and
# polls, feature detection and measurements in V8 14.6 / Node 26), with scripts/demo87_build.mjs (builds the test
# modules from text with wabt) and scripts/demo87_run.mjs (one measurement per process); figures: scripts/art87.py;
# link check: scripts/demo87_linkcheck.py. Cloned repositories and downloads stay in the git-ignored
# scripts/demo87_cache/.
import sys, os, importlib, json, statistics as st, datetime as dt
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

D = json.load(open(f'{ROOT}/scripts/demo87_out.json'))
exec(open(f'{ROOT}/scripts/gen87_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen87{part}.py').read())
