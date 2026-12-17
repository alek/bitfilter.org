# Article 5.06: AI accelerators, quantitatively (December 17, 2026).
# Demonstrations: scripts/demo66.py (spec ratios, roofline and decode model, systolic array, Amdahl, energy and TCO); figures scripts/art66.py.
import sys, os, importlib, html as H
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head, tex, texd, math
ROOT = '/Users/alek/apps/bitfilter-zine'

def a(text, ref):
    if ref.startswith('http') or ref.startswith('/'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'

import json
D = json.load(open(f'{ROOT}/scripts/demo66_out.json'))
exec(open(f'{ROOT}/scripts/gen66_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen66{part}.py').read())
