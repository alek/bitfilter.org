# Article 3.03: GPU programming pearls for AI (December 12, 2026). Demonstrations: scripts/demo39.py (Metal kernels on an Apple M4 GPU, and numpy).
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
D = json.load(open(f'{ROOT}/scripts/demo39_out.json'))
exec(open(f'{ROOT}/scripts/gen39_refs.py').read())
exec(open(f'{ROOT}/scripts/gen39a.py').read())
exec(open(f'{ROOT}/scripts/gen39b.py').read())
exec(open(f'{ROOT}/scripts/gen39c.py').read())
exec(open(f'{ROOT}/scripts/gen39d.py').read())
exec(open(f'{ROOT}/scripts/gen39_end.py').read())
