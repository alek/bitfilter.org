# Article 5.07: applied research at quantitative trading firms (December 17, 2026).
# Demonstrations: scripts/demo67.py (selection bias, PBO, fundamental law, Almgren-Chriss, covariance shrinkage);
# figures scripts/art67.py.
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
D = json.load(open(f'{ROOT}/scripts/demo67_out.json'))
exec(open(f'{ROOT}/scripts/gen67_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen67{part}.py').read())
