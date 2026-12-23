# Article 6.12: the Hacker News guide to books, 2026 (December 23, 2026).
# Source thread: https://news.ycombinator.com/item?id=51008021. Demonstration: scripts/demo85.py with the hand-built
# catalog scripts/demo85_books.py (book counts, categories, years, authors, nine earlier threads); figures:
# scripts/art85.py; link check: scripts/demo85_linkcheck.py. The thread's text stays in the git-ignored
# scripts/demo85_cache/ and is not republished: commenters are paraphrased, with at most a few quoted words.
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

D = json.load(open(f'{ROOT}/scripts/demo85_out.json'))
exec(open(f'{ROOT}/scripts/gen85_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen85{part}.py').read())
