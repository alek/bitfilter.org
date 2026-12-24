# Article 7.01: the New York underground and its scenes, 2024 to December 2026 (December 24, 2026). Opens issue 7.
# Demonstration: scripts/demo86.py (Wikipedia attention curves for the scene's artifacts; a geocoded map of the
# public places discussed, compared with the venues of articles 4.10 and 5.10), place list scripts/demo86_places.py,
# figures scripts/art86.py, link check scripts/demo86_linkcheck.py, source reading scripts/demo86_text.py. Fetched
# pages stay in the git-ignored scripts/demo86_cache/ and are paraphrased, with a few quoted words at most.
import sys, os, importlib, json
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'

def a(text, ref):
    if not (ref.startswith('http') or ref.startswith('/')): raise ValueError(ref)
    return f'<a href="{ref}">{text}</a>'

D = json.load(open(f'{ROOT}/scripts/demo86_out.json'))
exec(open(f'{ROOT}/scripts/gen86_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen86{part}.py').read())
