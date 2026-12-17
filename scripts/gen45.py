# Article 3.09: Programming languages for language-model authors (December 14, 2026).
# Demonstrations: scripts/demo45.py (a local 9B model writing Python and Tern, a toy language in scripts/tern.py;
# token counts; grammar-masked decoding on a toy model). Figures: scripts/art45.py.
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
def code(t, src, note=''):
    n = f'<p class="k-note k-quiet" style="max-width:60ch">{note}</p>' if note else ''
    sec(t, f'{head(t)}<pre class="k-data z-end" style="white-space:pre;overflow-x:auto;font-size:clamp(12px,1.6vw,17px);line-height:1.55;margin:0">{H.escape(src)}</pre>{n}')

import json
D = json.load(open(f'{ROOT}/scripts/demo45_out.json'))
exec(open(f'{ROOT}/scripts/gen45_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen45{part}.py').read())
