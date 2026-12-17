# Article 5.01: obfuscation, steganography and adversarial resistance to AI (December 15, 2026).
# Demonstrations: scripts/demo61.py (watermark erosion, crawler tarpit model, proof-of-work arithmetic, canaries, OpenAlex counts).
# Figures: scripts/art61.py.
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

import json
D = json.load(open(f'{ROOT}/scripts/demo61_out.json'))
exec(open(f'{ROOT}/scripts/gen61_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen61{part}.py').read())
