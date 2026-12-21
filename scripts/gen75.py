# Article 6.03: formal methods for AI-generated code, systems and hardware (December 21, 2026).
# Demonstrations: scripts/demo75.py (one protocol checked four ways, state explosion, vacuity, a weak specification,
# floating point, a braking controller and its sampling period); figures: scripts/art75.py.
import sys, os, importlib, json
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

D = json.load(open(f'{ROOT}/scripts/demo75_out.json'))
exec(open(f'{ROOT}/scripts/gen75_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen75{part}.py').read())
