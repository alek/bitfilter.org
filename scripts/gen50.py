# Article 4.02: Epistemic analytics: what prompts, KV caches and model knowledge reveal together (December 15, 2026).
# Demonstrations: scripts/demo50.py (OpenAlex counts; a popularity index from the public Mooncake KV-cache traces;
# what a cached fragment reveals about the task, by layer; demand versus model knowledge on PopQA entities). Figures: scripts/art50.py.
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
def pct(x, d=0): return f'{100 * x:.{d}f}%'

TITLE = 'Epistemic analytics: prompt logs, KV-cache statistics and model knowledge as a Google Trends for AI'
SUBTITLE = ('What can be learned where user prompts meet machine-encoded knowledge: query logs and Google Trends, provider usage studies and private insight pipelines, '
 'KV-cache reuse as a popularity index, reconstruction from cached fragments, long-tail knowledge and confidence probes, knowledge-gap maps, retrieval indexes, '
 'ads and product discovery in AI answers, and the privacy law around them')
import json
D = json.load(open(f'{ROOT}/scripts/demo50_out.json'))
exec(open(f'{ROOT}/scripts/gen50_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen50{part}.py').read())
