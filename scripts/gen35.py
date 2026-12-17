# Article 2.11: the reception of Wittgenstein since 2000, analytic and continental (December 12, 2026). Demonstrations: scripts/demo35.py.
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
D = json.load(open(f'{ROOT}/scripts/demo35_out.json'))
exec(open(f'{ROOT}/scripts/gen35_refs.py').read())
exec(open(f'{ROOT}/scripts/gen35a.py').read())
exec(open(f'{ROOT}/scripts/gen35b.py').read())
exec(open(f'{ROOT}/scripts/gen35c.py').read())
exec(open(f'{ROOT}/scripts/gen35d.py').read())
exec(open(f'{ROOT}/scripts/gen35_end.py').read())
