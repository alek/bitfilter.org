# Article 5.12: human and AI proofs of the most-studied open problems (December 18, 2026).
# Built on Damon Binder's Mathocalypse tracker (data file read as JSON, December 17 update).
# Demonstrations: scripts/demo72.py (abc triples, Artin's primitive roots, tracker counts); figures scripts/art72.py.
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

def status(state, checked, more):
    # the aside on every problem page: what the tracker records, how it was checked, where to read more
    return f'<b>Status.</b> {state}<br><br><b>Checked.</b> {checked}<br><br><b>Read more.</b> {more}'

import json
D = json.load(open(f'{ROOT}/scripts/demo72_out.json'))
exec(open(f'{ROOT}/scripts/gen72_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen72{part}.py').read())
