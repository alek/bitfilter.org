# Article 7.04: Metaxological art and the wire (December 26, 2026).
# Demonstration: scripts/demo89.py (submarine cable lengths from TeleGeography's public map API, traceroutes to five
# file mirrors, one page fetched over a raw TLS socket, the first addresses of cited net artworks); figures:
# scripts/art89.py; link check: scripts/demo89_linkcheck.py. Research aids: scripts/demo89_text.py, demo89_wp.py.
import sys, os, importlib, json, statistics as st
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

D = json.load(open(f'{ROOT}/scripts/demo89_out.json'))
exec(open(f'{ROOT}/scripts/gen89_refs.py').read())
for part in ('a', 'b', 'c', 'd', '_end'):
    exec(open(f'{ROOT}/scripts/gen89{part}.py').read())
