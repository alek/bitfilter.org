# Article 6.10: site operators against AI crawlers and agents: tarpits, labyrinths, proof of work, poisoning, deception
# and in-band signals (December 21, 2026).
# Demonstrations: scripts/demo83.py (robots.txt survey of the top 1,000 sites, tarpit babble against training-data
# filters, a crawler-scheduler model of tarpits); figures: scripts/art83.py; checks: scripts/demo83_abs.py (arXiv),
# scripts/demo83_crossref.py, scripts/demo83_linkcheck.py.
import sys, os, importlib, json
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head, math, tex
ROOT = '/Users/alek/apps/bitfilter-zine'

def a(text, ref):
    if ref.startswith('http') or ref.startswith('/'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'

D = json.load(open(f'{ROOT}/scripts/demo83_out.json'))
exec(open(f'{ROOT}/scripts/gen83_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen83{part}.py').read())
