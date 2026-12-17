# Article 2.08: generative retrieval, from DSI and GENRE to web-scale indexes and semantic-ID recommenders, through November 2026.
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

exec(open(f'{ROOT}/scripts/gen32_refs.py').read())
exec(open(f'{ROOT}/scripts/gen32a.py').read())
exec(open(f'{ROOT}/scripts/gen32b.py').read())
exec(open(f'{ROOT}/scripts/gen32c.py').read())
exec(open(f'{ROOT}/scripts/gen32_end.py').read())
