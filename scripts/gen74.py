# Article 6.02: training small language models on a budget (December 20, 2026).
# Demonstrations: scripts/demo74.py (memory and cost calculators, speedrun leaderboards, a tiny Muon/AdamW and LoRA/full
# fine-tuning experiment); figures: scripts/art74.py. Paper metadata cached by scripts/demo74_refs_fetch.py in scripts/demo74_cache/ (gitignored).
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

D = json.load(open(f'{ROOT}/scripts/demo74_out.json'))
exec(open(f'{ROOT}/scripts/gen74_refs.py').read())
for part in ('a', 'b', 'c', 'd', 'e', '_end'):
    exec(open(f'{ROOT}/scripts/gen74{part}.py').read())
