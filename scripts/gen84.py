# Article 6.11: the state of cybersecurity at the end of 2026, with forecasts for 2027
# (December 22, 2026).
# Demonstrations: scripts/demo84.py (CISA KEV catalog analysis with CVE publication dates; EPSS coverage of KEV);
# figures: scripts/art84.py; checks: scripts/demo84_abs.py (arXiv),
# scripts/demo84_crossref.py, scripts/demo84_linkcheck.py.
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

D = json.load(open(f'{ROOT}/scripts/demo84_out.json'))
exec(open(f'{ROOT}/scripts/gen84_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen84{part}.py').read())
