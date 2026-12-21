# Article 6.05: what Hacker News expects of AI in 2027, read against the research (December 21, 2026).
# Source thread: https://news.ycombinator.com/item?id=50977627. Demonstrations: scripts/demo78.py (thread statistics,
# topic counts, fifteen earlier threads, METR trend and bootstrap, NVD and KEV counts, the graded track record);
# figures: scripts/art78.py; checks: scripts/demo78_arxiv.py, scripts/demo78_crossref.py, scripts/demo78_linkcheck.py.
import sys, os, importlib, json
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

D = json.load(open(f'{ROOT}/scripts/demo78_out.json'))
exec(open(f'{ROOT}/scripts/gen78_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen78{part}.py').read())
