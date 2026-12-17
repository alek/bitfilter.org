# Article 4.09: William Gibson's work read through critical theory (December 15, 2026). Counts: scripts/demo57.py.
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
D = json.load(open(f'{ROOT}/scripts/demo57_out.json')) if os.path.exists(f'{ROOT}/scripts/demo57_out.json') else None
exec(open(f'{ROOT}/scripts/gen57_refs.py').read())
exec(open(f'{ROOT}/scripts/gen57a.py').read())
exec(open(f'{ROOT}/scripts/gen57b.py').read())
exec(open(f'{ROOT}/scripts/gen57c.py').read())
exec(open(f'{ROOT}/scripts/gen57d.py').read())
exec(open(f'{ROOT}/scripts/gen57e.py').read())
exec(open(f'{ROOT}/scripts/gen57_end.py').read())
