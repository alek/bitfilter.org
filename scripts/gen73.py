# Article 6.01: self-distillation in language-model post-training (December 18, 2026).
# Demonstrations: scripts/demo73.py (arXiv counts, kernel self-distillation, KL fits, a sharpening toy, model collapse);
# figures: scripts/art73.py. Paper metadata cached by scripts/demo73_refs_fetch.py in scripts/demo73_cache/ (gitignored).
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

D = json.load(open(f'{ROOT}/scripts/demo73_out.json'))
exec(open(f'{ROOT}/scripts/gen73_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen73{part}.py').read())
