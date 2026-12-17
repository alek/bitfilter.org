# Converts British to American spelling and date style in prose.
#   python3 scripts/american.py [--write] FILE...    (.html pages or generator .py files; dry run without --write)
# Leaves alone: URLs and other attributes except alt/content/title/data-title/data-part/text, <pre>, <code>, <script>,
# <style>, <blockquote>, math (data-tex), text inside curly quotes “…” (quotations), link text in Title Case
# (usually a paper title), and capitalised words mid-sentence (usually names, e.g. Ministry of Defence).
import re, sys, collections

EXCL_EXACT = {'rise', 'arise', 'wise', 'raise', 'praise', 'noise', 'poise', 'guise', 'mise', 'chemise', 'sunrise', 'uprise',
              'anise', 'valise', 'blaise', 'crise', 'cerise', 'reprise', 'braise', 'cruise', 'bruise', 'expertise', 'concise', 'precise'}
EXCL_END = ('advertise', 'advise', 'chastise', 'comprise', 'compromise', 'demise', 'despise', 'devise', 'disguise', 'enterprise',
            'excise', 'exercise', 'franchise', 'improvise', 'incise', 'merchandise', 'paradise', 'premise', 'promise', 'revise',
            'supervise', 'surmise', 'surprise', 'televise', 'treatise', 'apprise', 'appraise', 'circumcise', 'noise', 'wise',
            'precise', 'concise', 'expertise', 'cruise', 'praise', 'raise', 'guise')
OUR = ['colour', 'behaviour', 'favour', 'honour', 'labour', 'neighbour', 'rumour', 'humour', 'harbour', 'flavour', 'vapour',
       'vigour', 'rigour', 'savour', 'endeavour', 'armour', 'odour', 'parlour', 'tumour', 'clamour', 'saviour', 'valour',
       'splendour', 'candour', 'ardour', 'fervour']
SUBS = [  # substring replacements inside a word (lowercase)
 ('modelling', 'modeling'), ('modelled', 'modeled'), ('modeller', 'modeler'), ('labelled', 'labeled'), ('labelling', 'labeling'),
 ('travelled', 'traveled'), ('travelling', 'traveling'), ('traveller', 'traveler'), ('cancelled', 'canceled'), ('cancelling', 'canceling'),
 ('signalled', 'signaled'), ('signalling', 'signaling'), ('fuelled', 'fueled'), ('fuelling', 'fueling'), ('levelled', 'leveled'),
 ('levelling', 'leveling'), ('channelled', 'channeled'), ('channelling', 'channeling'), ('tunnelling', 'tunneling'), ('tunnelled', 'tunneled'),
 ('funnelled', 'funneled'), ('funnelling', 'funneling'), ('totalled', 'totaled'), ('totalling', 'totaling'), ('counselling', 'counseling'),
 ('counsellor', 'counselor'), ('dialled', 'dialed'), ('dialling', 'dialing'), ('quarrelled', 'quarreled'), ('rivalled', 'rivaled'),
 ('equalled', 'equaled'), ('equalling', 'equaling'), ('marshalled', 'marshaled'), ('jewellery', 'jewelry'), ('labeller', 'labeler'),
 ('defence', 'defense'), ('offence', 'offense'), ('pretence', 'pretense'), ('licence', 'license'),
 ('practised', 'practiced'), ('practising', 'practicing'), ('judgement', 'judgment'), ('acknowledgement', 'acknowledgment'),
 ('catalogued', 'cataloged'), ('cataloguing', 'cataloging'), ('artefact', 'artifact'), ('sceptic', 'skeptic'), ('aluminium', 'aluminum'), ('catalogue', 'catalog'), ('analogue', 'analog'),
 ('encyclopaedi', 'encyclopedi'), ('paediatric', 'pediatric'), ('anaesthe', 'anesthe'), ('haemorrhag', 'hemorrhag'), ('oesophag', 'esophag'),
 ('foetus', 'fetus'), ('orthopaedic', 'orthopedic'), ('manoeuvr', 'maneuver'), ('smoulder', 'smolder'), ('sulphur', 'sulfur'),
 ('focussed', 'focused'), ('focussing', 'focusing'), ('benefitted', 'benefited'), ('benefitting', 'benefiting'),
 ('fulfilment', 'fulfillment'), ('enrolment', 'enrollment'), ('instalment', 'installment'), ('speciality', 'specialty'),
 ('specialities', 'specialties'), ('greyscale', 'grayscale'), ('aeroplane', 'airplane'), ('oestrogen', 'estrogen'),
]
WORDS = {  # whole-word replacements (lowercase)
 'grey': 'gray', 'greys': 'grays', 'greyed': 'grayed', 'greyish': 'grayish', 'whilst': 'while', 'amongst': 'among', 'learnt': 'learned',
 'spelt': 'spelled', 'ageing': 'aging', 'programme': 'program', 'programmes': 'programs', 'enrol': 'enroll', 'enrols': 'enrolls',
 'fulfil': 'fulfill', 'fulfils': 'fulfills', 'skilful': 'skillful', 'skilfully': 'skillfully', 'wilful': 'willful', 'instil': 'instill',
 'instils': 'instills', 'distil': 'distill', 'distils': 'distills', 'maths': 'math', 'towards': 'toward', 'practise': 'practice',
 'practises': 'practices', 'plough': 'plow', 'ploughs': 'plows', 'mould': 'mold', 'moulds': 'molds', 'cosy': 'cozy',
 'centre': 'center', 'centres': 'centers', 'centred': 'centered', 'centring': 'centering', 'theatre': 'theater', 'theatres': 'theaters',
 'fibre': 'fiber', 'fibres': 'fibers', 'litre': 'liter', 'litres': 'liters', 'calibre': 'caliber', 'spectre': 'specter',
 'sombre': 'somber', 'lustre': 'luster', 'meagre': 'meager', 'sabre': 'saber', 'epicentre': 'epicenter', 'manoeuvre': 'maneuver',
 'manoeuvres': 'maneuvers', 'analyse': 'analyze', 'analysed': 'analyzed', 'analysing': 'analyzing', 'analyser': 'analyzer',
 'analysers': 'analyzers', 'paralyse': 'paralyze', 'paralysed': 'paralyzed', 'paralysing': 'paralyzing', 'catalyse': 'catalyze',
 'catalysed': 'catalyzed', 'catalysing': 'catalyzing', 'hydrolyse': 'hydrolyze', 'electrolyse': 'electrolyze',
}
CAP_ONLY_LOWER = {'centre', 'centres', 'theatre', 'theatres', 'programme', 'programmes'}  # capitalised: likely a name

def am(w):
    """American form of a lowercase word, or None."""
    if w in WORDS: return WORDS[w]
    if w.endswith('metre') or w.endswith('metres'): return w.replace('metre', 'meter')
    for s, t in SUBS:
        if s in w: return w.replace(s, t)
    for s in OUR:
        i = w.find(s)
        if i >= 0 and (i == 0 or w[:i] in ('un', 'dis', 'mis', 'multi', 'non', 'mal', 'over', 'well')):
            return w[:i] + s.replace('our', 'or') + w[i + len(s):]
    m = re.fullmatch(r'([a-z]+?)is(ation|ations|ational|e|es|ed|ing|er|ers|able|ability)', w)
    if m and len(m.group(1)) >= 3:
        stem, suf = m.groups()
        if suf.startswith('ation'):
            return None if w.startswith('improvis') else f'{stem}iz{suf}'
        base = stem + 'ise'
        if base in EXCL_EXACT or base.endswith(EXCL_END) or base.endswith('wise'): return None
        return f'{stem}iz{suf}'
    return None

MONTHS = 'January|February|March|April|May|June|July|August|September|October|November|December'
MON = 'Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec'
def dates(t, log):
    def r(pat, f):
        nonlocal t
        def g(m):
            out = f(m); log[(m.group(0), out)] += 1; return out
        t = re.sub(pat, g, t)
    r(rf'\b(\d{{1,2}})[–-](\d{{1,2}}) ({MONTHS})(?: (\d{{4}}))?\b', lambda m: f'{m[3]} {m[1]}–{m[2]}' + (f', {m[4]}' if m[4] else ''))
    r(rf'\b(\d{{1,2}}) ({MONTHS}) (\d{{4}})\b', lambda m: f'{m[2]} {int(m[1])}, {m[3]}')
    r(rf'\b(\d{{1,2}}) ({MON}) (\d{{4}})\b', lambda m: f'{m[2]} {int(m[1])}, {m[3]}')
    r(rf'\b(\d{{1,2}}) ({MONTHS})\b(?! \d)', lambda m: f'{m[2]} {int(m[1])}')
    return t

SENT = re.compile(r'(^|[.!?:;(\[“"\'—–]\s*|^\s*)$')
def prose(t, log, start=True):
    """Convert one run of prose (no tags, no quotations)."""
    def g(m):
        w = m.group(0); low = w.lower(); a = am(low)
        if not a: return w
        if w.isupper() and len(w) > 1: out = a.upper()
        elif w[0].isupper():
            before = t[:m.start()]
            if low in CAP_ONLY_LOWER: return w
            if not (SENT.search(before) or (before == '' and start)): return w
            out = a[0].upper() + a[1:]
        else: out = a
        log[(w, out)] += 1; return out
    t = re.sub(r'[A-Za-z]+', g, t)
    t = re.sub(r'\bper cent\b', lambda m: (log.__setitem__(('per cent', 'percent'), log[('per cent', 'percent')] + 1), 'percent')[1], t)
    return dates(t, log)

def display(v, log):
    """k-display text like 'AUTHORI|SATION' or 'NEAREST|NEIGHBOURS': convert, keeping the line breaks ('|')."""
    up = lambda p: re.sub(r'[A-Za-z]+', lambda m: (am(m.group(0).lower()) or m.group(0).lower()).upper() if m.group(0).isupper() else m.group(0), p)
    out = []
    for wd in v.split(' '):
        parts = wd.split('|'); each = [up(p) for p in parts]
        if each != parts:  # whole words on separate lines
            log[(wd, '|'.join(each))] += 1; out.append('|'.join(each)); continue
        joined = ''.join(parts); conv = up(joined)  # one word broken across lines
        if conv == joined: out.append(wd); continue
        log[(joined, conv)] += 1
        if len(conv) == len(joined):
            res, k = [], 0
            for p in parts: res.append(conv[k:k + len(p)]); k += len(p)
            out.append('|'.join(res))
        else: out.append(conv)
    return ' '.join(out)

def titlecase(s):
    ws = [w for w in re.findall(r'[A-Za-z]+', re.sub(r'<[^>]+>', '', s)) if len(w) > 3]
    return len(ws) >= 2 and sum(w[0].isupper() for w in ws) / len(ws) > 0.6

class Quotes:
    def __init__(self): self.open = False
    def run(self, text, log, start=True):
        out, buf, first = [], '', True
        for ch in re.split(r'([“”])', text):
            if ch == '“': out.append(prose(buf, log, start and first) if not self.open else buf); buf = ''; self.open = True; out.append(ch); first = False
            elif ch == '”': out.append(buf); buf = ''; self.open = False; out.append(ch); first = False
            else: buf += ch
        out.append(prose(buf, log, start and first) if not self.open else buf)
        return ''.join(out)

ATTRS = ('alt', 'content', 'title', 'data-title', 'data-part', 'aria-label')
SKIP = {'pre', 'code', 'script', 'style', 'blockquote'}
def html(s, log):
    out, depth, q = [], collections.Counter(), Quotes()
    pos, link_skip, after_block = 0, False, True
    for m in re.finditer(r'<!--.*?-->|<(/?)([a-zA-Z0-9-]+)((?:[^>"\']|"[^"]*"|\'[^\']*\')*)>', s, re.S):
        text = s[pos:m.start()]
        if text:
            if any(depth[t] for t in SKIP) or link_skip or depth['tex']: out.append(text)
            else: out.append(q.run(text, log, after_block))
            after_block = False if text.strip() else after_block
        tag = m.group(0); pos = m.end()
        if tag.startswith('<!--'):
            if tag == '<!--tex-->': depth['tex'] = 1
            elif tag == '<!--/tex-->': depth['tex'] = 0
            out.append(tag); continue
        close, name, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if name in SKIP: depth[name] += -1 if close else (0 if attrs.rstrip().endswith('/') else 1)
        if name in ('p', 'li', 'td', 'th', 'dd', 'dt', 'h1', 'h2', 'h3', 'figcaption', 'aside', 'title', 'section', 'br', 'div'): after_block = True
        if name == 'a' and not close:
            end = s.find('</a>', pos); link_skip = titlecase(s[pos:end])
        if name == 'a' and close: link_skip = False
        if not close and attrs:
            def fa(am_):
                k, v = am_.group(1), am_.group(2)
                if k == 'text' and name == 'k-display': return f'{k}="{display(v, log)}"'
                if k in ATTRS and not (name == 'meta' and 'name="viewport"' in attrs):
                    return f'{k}="{Quotes().run(v, log)}"'
                return am_.group(0)
            tag = re.sub(r'([a-zA-Z-]+)="([^"]*)"', fa, tag)
        out.append(tag)
    out.append(q.run(s[pos:], log))
    return ''.join(out)

def python(s, log):
    """Generator sources: convert string literals' prose; protect URLs, code() blocks, quotations, Title Case link text."""
    keep = []
    def hold(m): keep.append(m.group(0)); return f'\x00{len(keep) - 1}\x00'
    s = re.sub(r"code\('[^']*', '''.*?'''", hold, s, flags=re.S)
    s = re.sub(r'https?://[^\s\'"]+|/issues/[^\s\'"]*|[\w.-]+\.(?:py|json|png|html|mjs|js|css|pt|npy)\b', hold, s)
    s = re.sub(r'data-tex="[^"]*"|tex\(r?(["\']).*?\1\)|texd\(r?(["\']).*?\2\)|\(\'[^\']*\', r\'[^\']*\'\)', hold, s)
    s = re.sub(r"\ba\((['\"])(.*?)\1,", lambda m: hold(m) if titlecase(m.group(2)) else m.group(0), s)
    s = re.sub(r"(opener|essay|shout)\(([^,]*), '([A-Z| ?]+)'", lambda m: f"{m.group(1)}({m.group(2)}, '{display(m.group(3), log)}'", s)
    s = re.sub(r"opener\((\d+), '([^']*)', '([A-Z| ?]+)'", lambda m: f"opener({m.group(1)}, '{m.group(2)}', '{display(m.group(3), log)}'", s)
    s = re.sub(r"(h\.page\('[^']*', '[^']*', '[^']*', '[^']*',\s*'[^']*',\s*)'([A-Z| ]+)'", lambda m: f"{m.group(1)}'{display(m.group(2), log)}'", s, flags=re.S)
    lines_ = s.split('\n'); out = []
    q = Quotes()
    for ln in lines_:
        if ln.lstrip().startswith(('import ', 'from ', 'def ', 'class ')) or re.match(r'\s*[A-Za-z_]+ = [\'"]', ln) and 'http' in ln:
            out.append(ln); continue
        out.append(q.run(ln, log, False))
    s = '\n'.join(out)
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], s)

if __name__ == '__main__':
    write = '--write' in sys.argv
    files = [f for f in sys.argv[1:] if f != '--write']
    total = collections.Counter()
    for f in files:
        s = open(f).read(); log = collections.Counter()
        t = python(s, log) if f.endswith('.py') else html(s, log)
        total.update(log)
        if write and t != s: open(f, 'w').write(t)
    for (a, b), n in sorted(total.items(), key=lambda x: -x[1]): print(f'{n:5d}  {a} → {b}')
    print(f'{sum(total.values())} replacements in {len(files)} files' + ('' if write else ' (dry run)'))
