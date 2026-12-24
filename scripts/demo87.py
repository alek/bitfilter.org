# Demonstration for article 7.02 (WebAssembly, December 24, 2026). Three parts, about ten minutes in all:
#  1. The standards process, read from its own records: the history of WebAssembly/proposals (every commit
#     of README.md and finished-proposals.md since October 2018) gives when each proposal entered each phase;
#     the Community Group's meeting notes (WebAssembly/meetings, main/2017-2026) give meetings, attendance,
#     straw polls and which topics were discussed each year. Both repositories are cloned into the git-ignored
#     scripts/demo87_cache/ (https://github.com/WebAssembly/proposals, https://github.com/WebAssembly/meetings).
#  2. What one engine ships: V8 14.6 in Node 26, probed with wasm-feature-detect (npm, Apache-2.0).
#  3. Small measurements on the same engine, each configuration in a fresh process, repeated: bounds checks
#     (guard regions versus explicit checks, 32-bit versus 64-bit memories), the compiler tiers (the DrumBrake
#     interpreter, Liftoff, Turbofan/Turboshaft and dynamic tiering) and lazy versus eager compilation.
#     Modules are built from text by scripts/demo87_build.mjs; each run is scripts/demo87_run.mjs.
# Output: scripts/demo87_out.json (derived numbers only).
import os, re, json, subprocess, statistics as st, datetime as dt, collections
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, 'demo87_cache')
OUT = {}

def sh(*a, **k): return subprocess.run(a, capture_output=True, text=True, check=True, **k).stdout

# ------------------------------------------------------------------ 1a. proposal phases over time
P = os.path.join(C, 'proposals')
commits = [l.split() for l in sh('git', '-C', P, 'log', '--reverse', '--format=%H %ad', '--date=short').splitlines()]
def parse(md):
    refs = dict(re.findall(r'^\[([^\]]+)\]:\s*(\S+)', md, re.M))
    phase = None; got = {}
    for line in md.splitlines():
        m = re.match(r'#+\s*Phase (\d)', line)
        if m: phase = int(m.group(1)); continue
        if re.match(r'#+\s*(Standardized|Finished)', line): phase = 5; continue
        if re.match(r'#+\s*Phase 0', line) or line.startswith('## Implementation') or line.startswith('## Contributing'): phase = None
        m = re.match(r'\|\s*\[([^\]]+)\]\[([^\]]+)\]', line)
        if m and phase is not None:
            url = refs.get(m.group(2), m.group(2)).lower().rstrip('/').replace('/blob/main/mvp.md', '/mvp')
            key = url.split('/')[-1]
            got[key] = (phase, m.group(1))
    return got
first = collections.defaultdict(dict); names = {}
for h, d in commits:
    md = ''
    for f in ('README.md', 'finished-proposals.md'):
        try: md += '\n' + sh('git', '-C', P, 'show', f'{h}:{f}')
        except subprocess.CalledProcessError: pass
    for key, (ph, name) in parse(md).items():
        names[key] = name
        if ph not in first[key]: first[key][ph] = d
latest = parse(open(os.path.join(P, 'README.md')).read() + '\n' + open(os.path.join(P, 'finished-proposals.md')).read())
def days(a, b): return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days
props = []
for key, ph in first.items():
    cur = latest.get(key, (None,))[0]
    props.append({'key': key, 'name': names[key], 'now': cur, 'first': ph})
# time spent between entering phase p and phase p+1, for transitions observed inside the record
trans = collections.defaultdict(list)
for p in props:
    f = p['first']
    for a in (1, 2, 3, 4):
        if a in f and a + 1 in f and f[a + 1] > f[a]:
            trans[f'{a}->{a+1}'].append({'key': p['key'], 'days': days(f[a], f[a + 1])})
OUT['phases'] = {
    'record_start': commits[0][1], 'record_end': commits[-1][1], 'commits': len(commits),
    'proposals_seen': len(props),
    'now': collections.Counter(str(p['now']) for p in props),
    'transitions': {k: {'n': len(v), 'median_days': st.median(x['days'] for x in v), 'max': max(v, key=lambda x: x['days'])} for k, v in trans.items()},
    'proposals': sorted(props, key=lambda p: min(p['first'].values())),
}

# ------------------------------------------------------------------ 1b. Community Group meeting notes
M = os.path.join(C, 'meetings', 'main')
TOPICS = {
    'garbage collection': r'\bGC\b|garbage collect', 'exception handling': r'exception|exnref', 'memory64': r'memory64|memory 64',
    'stack switching / JSPI': r'stack.switching|JSPI|promise integration|wasmfx|typed continuations',
    'component model / WASI': r'component model|\bWASI\b|\bWIT\b', 'threads and shared memory': r'shared.everything|\bthreads?\b',
    'strings': r'stringref|string builtins|js.string', 'SIMD': r'\bSIMD\b', 'profiles and determinism': r'\bprofiles?\b|determinis',
    'spec process and SpecTec': r'SpecTec|spec text|formal', 'ESM and JS integration': r'\bESM\b|module integration|custom descriptors',
    'branch and compilation hints': r'branch hint|compilation hint'}
years = {}
today = dt.date(2026, 12, 24)
for y in range(2017, 2027):
    d = os.path.join(M, str(y))
    if not os.path.isdir(d): continue
    rows = []
    for f in sorted(os.listdir(d)):
        if not f.startswith('CG') or not f.endswith('.md'): continue
        t = open(os.path.join(d, f), encoding='utf-8', errors='replace').read()
        notes = t.split('## Meeting Notes', 1)[1] if '## Meeting Notes' in t else ''
        if len(notes) < 400: continue      # agenda only, or notes not filled in
        att = re.search(r'#+\s*(Attendees|Roll call)(.*?)(\n#+\s)', notes, re.S | re.I)
        n_att = len(re.findall(r'^\s*[-*]\s+\S', att.group(2), re.M)) if att else None
        polls = len(re.findall(r'^\s*\|\s*(SF|Strongly For|For)\s*\|', notes, re.M | re.I)) + len(re.findall(r'^\s*(SF|Strongly for)\s*[:|]', notes, re.M | re.I))
        rows.append({'att': n_att, 'polls': polls, 'words': len(notes.split()),
                     'topics': [k for k, r in TOPICS.items() if re.search(r, notes, re.I)]})
    if not rows: continue
    atts = [r['att'] for r in rows if r['att']]
    years[y] = {'meetings': len(rows), 'median_attendees': st.median(atts) if atts else None,
                'polls': sum(r['polls'] for r in rows), 'words': sum(r['words'] for r in rows),
                'topics': {k: sum(k in r['topics'] for r in rows) for k in TOPICS}}
OUT['meetings'] = years

# ------------------------------------------------------------------ 2. feature detection
sh('node', os.path.join(HERE, 'demo87_build.mjs'))
OUT['sizes'] = json.load(open(os.path.join(C, 'wasm', 'sizes.json')))
def run(flags, *args):
    return json.loads(sh('node', *flags, os.path.join(HERE, 'demo87_run.mjs'), *args).strip().splitlines()[-1])
OUT['node'] = sh('node', '--version').strip(); OUT['v8'] = sh('node', '-p', 'process.versions.v8').strip()
OUT['features'] = {'default': run([], 'features'), 'staging': run(['--wasm-staging'], 'features')}

# ------------------------------------------------------------------ 3. measurements
REP = 7
def med(flags, *args, key='ms'):
    v = [run(flags, *args)[key] for _ in range(REP)]
    return {'median': st.median(v), 'min': min(v), 'max': max(v)}
BCONF = {
    'mem32 guard regions': ([], 'rand32'),
    'mem32 explicit checks': (['--wasm-enforce-bounds-checks'], 'rand32'),
    'mem64 guard regions': ([], 'rand64'),
    'mem64 explicit checks': (['--no-wasm-memory64-trap-handling'], 'rand64'),
    'mem32 no checks (unsafe)': (['--experimental-wasm-skip-bounds-checks'], 'rand32'),
}
# interleave configurations so that load from other work on the machine falls on all of them alike
# The machine was shared with other heavy work (load average 15-40), so the minimum of 15 runs is reported as the
# best estimate of each configuration's cost, with the median alongside.
OUT['bounds'] = {}
for label, exp, mask in (('random 16 MiB', 'rand', 16 * 1024 * 1024 - 4), ('random 32 KiB', 'rand', 32 * 1024 - 4), ('scan 32 KiB', 'scan', 0)):
    braw = collections.defaultdict(list)
    for _ in range(15):
        for name, (fl, mod) in BCONF.items():
            m = mod.replace('rand', 'scan') if exp == 'scan' else mod
            braw[name].append(run(fl, exp, m, str(mask))['ms'])
    OUT['bounds'][label] = {k: {'median': st.median(v), 'min': min(v), 'max': max(v), 'n': len(v)} for k, v in braw.items()}
OUT['load'] = sh('sysctl', '-n', 'vm.loadavg').strip()
# What the optimizing compiler emitted for the scan loop: code size and the number of compare-and-branch-if-higher
# pairs (the shape of an explicit bounds check on arm64), from V8's own disassembler (--print-wasm-code).
def disasm(flags, mod):
    js = f"new WebAssembly.Module(require('fs').readFileSync({json.dumps(os.path.join(C, 'wasm', mod + '.wasm'))}))"
    t = subprocess.run(['node', '--print-wasm-code', '--no-liftoff', '--no-wasm-lazy-compilation', *flags, '-e', js], capture_output=True, text=True).stdout
    size = int(re.search(r'Instructions \(size = (\d+)\)', t).group(1))
    ins = re.findall(r'^0x[0-9a-f]+\s+[0-9a-f]+\s+[0-9a-f]{8}\s+(.*)$', t, re.M)
    checks = sum(1 for a, b in zip(ins, ins[1:]) if a.startswith('cmp x') and b.startswith('b.hs'))
    open(os.path.join(C, f'disasm_{mod}{"_enforced" if flags else ""}.txt'), 'w').write(t)
    return {'bytes': size, 'checks': checks}
OUT['disasm'] = {'mem32 guard regions': disasm([], 'scan32'), 'mem32 explicit checks': disasm(['--wasm-enforce-bounds-checks'], 'scan32'),
                 'mem64 guard regions': disasm([], 'scan64')}
print(OUT['disasm'])
# (--wasm-jitless, V8's DrumBrake interpreter, is accepted by Node 26 but has no effect: release builds of Node
# are compiled without it, so the interpreter tier is not measured here.)
tiers = {'dynamic tiering (default)': [], 'Liftoff only': ['--liftoff-only'], 'optimizing only': ['--no-liftoff']}
curves = {}
for name, fl in tiers.items():
    runs = [run(fl, 'matmul', '160', '30')['ms'] for _ in range(REP)]
    curves[name] = [st.median(col) for col in zip(*runs)]
OUT['tiers'] = curves
comp = {'lazy (default)': [], 'eager Liftoff': ['--no-wasm-lazy-compilation', '--liftoff-only'],
        'eager optimizing': ['--no-wasm-lazy-compilation', '--no-liftoff']}
OUT['compile'] = {}
for name, fl in comp.items():
    rs = [run(fl, 'compile') for _ in range(REP)]
    OUT['compile'][name] = {k: st.median(r[k] for r in rs) for k in ('compile', 'instantiate', 'firstCalls', 'total')}
OUT['cpu'] = sh('sysctl', '-n', 'machdep.cpu.brand_string').strip()
json.dump(OUT, open(os.path.join(HERE, 'demo87_out.json'), 'w'), indent=1, default=str)
for lab, b in OUT['bounds'].items():
    for k, v in b.items(): print(lab, k, round(v['min'], 1), round(v['median'], 1))
print(json.dumps(OUT['compile'], indent=1))
print({k: (v[0], v[-1]) for k, v in OUT['tiers'].items()})
print(OUT['phases']['now'], OUT['phases']['transitions'])
for y, v in years.items(): print(y, v['meetings'], v['median_attendees'], v['polls'])

# ------------------------------------------------------------------ 1c. every recorded five-point poll
# A poll is recorded in the notes as a question followed by a table |SF|F|N|A|SA| and a row of counts.
polls = []
for y in sorted(os.listdir(M)):
    if not y.isdigit() or int(y) > 2026: continue
    for f in sorted(os.listdir(os.path.join(M, y))):
        if not f.endswith('.md'): continue
        lines_ = open(os.path.join(M, y, f), encoding='utf-8', errors='replace').read().splitlines()
        for i, l in enumerate(lines_):
            if re.match(r'^\s*\|\s*SF\s*\|\s*F\s*\|\s*N\s*\|\s*A\s*\|\s*SA\s*\|', l):
                row = next((x for x in lines_[i + 1:i + 4] if re.search(r'\d', x) and '|' in x), None)
                if not row: continue
                nums = [int(n) if n.isdigit() else 0 for n in [c.strip() for c in row.strip().strip('|').split('|')][:5]]
                if len(nums) < 5: continue
                q = ''
                for back in range(1, 14):
                    t = re.sub(r'[*_#]', '', lines_[i - back]).strip()
                    if not t or re.fullmatch(r'(straw )?poll:?', t, re.I): continue
                    if re.match(r'(straw )?poll', t, re.I) and len(t) > 12: q = t; break
                    if not q and (t.endswith('?') or t.endswith(':')): q = t
                    if t.startswith('|'): break
                if not q: q = next((re.sub(r'[*_#]', '', lines_[i - b]).strip() for b in range(1, 6) if lines_[i - b].strip()), '')
                polls.append({'file': f'{y}/{f}', 'q': q[:300], 'v': nums})
def contested(p): return p['v'][3] + p['v'][4]
OUT['polls'] = {'n': len(polls), 'with_against': sum(1 for p in polls if contested(p) > 0),
                'with_strongly_against': sum(1 for p in polls if p['v'][4] > 0),
                'total_votes_median': st.median(sum(p['v']) for p in polls) if polls else None,
                'by_year': collections.Counter(p['file'][:4] for p in polls),
                'most_contested': sorted(polls, key=lambda p: (-contested(p) / max(1, sum(p['v'])), -contested(p)))[:12],
                'all': polls}
json.dump(OUT, open(os.path.join(HERE, 'demo87_out.json'), 'w'), indent=1, default=str)
print('polls', OUT['polls']['n'], OUT['polls']['with_against'], OUT['polls']['with_strongly_against'])
for p in OUT['polls']['most_contested']: print(p['file'], p['v'], p['q'][:140])
