# Demonstrations for article 4.01 (Rust, its ecosystem, AI-generated Rust and internals).
# python3 scripts/demo49.py [A|B|C|D|E|F ...] -> scripts/demo49_out.json (parts merged into the existing file).
#  A  a local model (qwen3.5:9b via ollama) writes 14 ownership-heavy Rust functions; rustc + hidden tests; two repair rounds
#     with the compiler's own error text, then extra unseen tests on two passing solutions. Replies cached in
#     scripts/demo49_runs.json (reruns are free). The first run's per-task outcome is kept as llm_run1 in the output.
#  B  type layout: size_of / align_of, niche optimization.      C  borrow-checker error gallery (rustc error codes).
#  D  binary size and compile time: hello world (Rust and C); monomorphization (one generic sort, 1 to 40 types).
#  E  dependency count, unsafe count and build time of an axum + tokio + serde hello world (offline, cached crates).
#  F  contention: Mutex vs atomic vs per-thread counters, 8 threads.
# Rust 1.93.0 stable on an Apple M4 laptop. Build products go to $DEMO49_BUILD (default: a temp dir).
import json, os, re, subprocess, sys, time, hashlib, tempfile, urllib.request, shutil, glob
HERE = os.path.dirname(os.path.abspath(__file__)); DD = f'{HERE}/demo49'
B = os.environ.get('DEMO49_BUILD') or tempfile.mkdtemp(prefix='demo49_'); os.makedirs(B, exist_ok=True)
OUTF = f'{HERE}/demo49_out.json'; OUT = json.load(open(OUTF)) if os.path.exists(OUTF) else {}
PARTS = sys.argv[1:] or list('ABCDEF')
def run(cmd, **k): return subprocess.run(cmd, capture_output=True, text=True, **k)
OUT['rustc'] = run(['rustc', '--version']).stdout.strip()

# ------------------------------------------------------------------ A. a local model writes Rust
if 'A' in PARTS:
    sys.path.insert(0, HERE); from demo49_tasks import TASKS
    MODEL = 'qwen3.5:9b'; CACHE = f'{HERE}/demo49_runs.json'
    C = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    SYS = ('You are an expert Rust programmer. Write Rust 2021 code for stable Rust using only the standard library. '
           'Reply with exactly one ```rust code block containing the requested items and any helpers they need. '
           'Do not write a main function or tests.')
    def chat(msgs, n):
        key = hashlib.sha256(json.dumps(msgs).encode()).hexdigest()
        if key not in C:
            body = json.dumps({'model': MODEL, 'messages': msgs, 'stream': False, 'think': False,
                               'options': {'temperature': 0, 'seed': 7, 'num_predict': n}}).encode()
            r = json.load(urllib.request.urlopen(urllib.request.Request('http://localhost:11434/api/chat', body,
                          {'Content-Type': 'application/json'}), timeout=600))
            C[key] = r['message']['content']; json.dump(C, open(CACHE, 'w'), indent=0)
        return C[key]
    def extract(r):
        m = re.search(r'```(?:rust|rs)?[ \t]*\n(.*?)(?:```|\Z)', r, re.S)
        return (m.group(1) if m else r).strip()
    def check(t, code):
        code2 = re.sub(r'\bfn\s+main\s*\(', 'fn _model_main(', code)
        # The prompt says the file already has the task's use line; if the model repeats it, do not add it twice
        # (the first run added it anyway, causing E0252 on parse_kv; fixed and rerun on the cached replies).
        uses = t.get('uses', '') if t.get('uses', '').rstrip(';') not in code else ''
        src = uses + '\n' + code2 + \
              '\n#[allow(unused)]\nfn main() {\n' + t['tests'] + '\nprintln!("ok");\n}\n'
        d = f'{B}/llm'; os.makedirs(d, exist_ok=True); f = f'{d}/{t["name"]}.rs'; open(f, 'w').write(src)
        c = run(['rustc', '--edition', '2021', '-A', 'warnings', '-o', f[:-3], f])
        if c.returncode:
            errs = [l for l in c.stderr.splitlines() if l.startswith('error') and not l.startswith('error: aborting')]
            codes = [(re.match(r'error\[(E\d{4})\]', l) or [None, 'other'])[1] for l in errs]
            return dict(status='compile', codes=codes or ['other'], first=errs[0] if errs else '', fb=c.stderr[:2500])
        r = run([f[:-3]], timeout=60)
        if r.returncode or 'ok' not in r.stdout:
            return dict(status='test', fb='The code compiled, but a hidden test failed:\n' + (r.stderr.strip()[:800] or 'no output'))
        return dict(status='pass')
    def smells(code):
        code = re.sub(r'//[^\n]*', '', code)  # count code, not comments
        return dict(clone=len(re.findall(r'\.clone\(\)', code)), unwrap=len(re.findall(r'\.unwrap\(\)|\.expect\(', code)),
                    unsafe=len(re.findall(r'\bunsafe\b', code)), rc_refcell=len(re.findall(r'Rc<RefCell|RefCell<', code)),
                    arc_mutex=len(re.findall(r'Arc<Mutex|Mutex<', code)), to_string=len(re.findall(r'\.to_string\(\)|\.to_owned\(\)|String::from', code)),
                    lines=len([l for l in code.splitlines() if l.strip()]))
    def clippy(t, code):
        code2 = re.sub(r'\bfn\s+main\s*\(', 'fn _model_main(', code)
        f = f'{B}/llm/clippy_{t["name"]}.rs'; open(f, 'w').write('#![allow(dead_code)]\n' + (t.get('uses', '') if t.get('uses', '').rstrip(';') not in code else '') + '\n' + code2 + '\nfn main() {}\n')
        c = run(['clippy-driver', '--edition', '2021', '--crate-type', 'bin', '-o', f[:-3], f])
        return sorted(set(re.findall(r'clippy::([a-z_]+)', c.stderr)))
    rows = []
    for t in TASKS:
        user = f"Write this in Rust:\n\n{t['sig']}\n\n{t['desc']}" + (f"\n\nThe file already has: {t['uses']}" if t.get('uses') else '')
        msgs = [{'role': 'system', 'content': SYS}, {'role': 'user', 'content': user}]
        hist = []
        for rnd in range(3):
            rep = chat(msgs, 900 if rnd == 0 else 700); code = extract(rep); res = check(t, code)
            hist.append(dict(round=rnd, status=res['status'], codes=res.get('codes', []), first=res.get('first', ''), code=code, smells=smells(code)))
            print(t['name'], rnd, res['status'], res.get('codes', ''), res.get('first', '')[:100], flush=True)
            if res['status'] == 'pass' or rnd == 2: break
            msgs = msgs + [{'role': 'assistant', 'content': rep},
                           {'role': 'user', 'content': ('rustc rejected the code:\n\n' + res['fb'] if res['status'] == 'compile' else res['fb'])
                            + '\n\nFix it. Reply with the complete corrected code in one ```rust block.'}]
        final = hist[-1]
        rows.append(dict(name=t['name'], rounds=hist, passed_at=next((h['round'] for h in hist if h['status'] == 'pass'), None),
                         clippy=clippy(t, final['code']) if final['status'] == 'pass' else []))
    # Extra, unseen tests for tasks whose hidden tests are thin: run on the final passing code.
    for t, r in zip(TASKS, rows):
        if 'extra' not in t or r['passed_at'] is None: continue
        code = r['rounds'][-1]['code']; uses = t.get('uses', '') if t.get('uses', '').rstrip(';') not in code else ''
        f = f'{B}/llm/extra_{t["name"]}.rs'
        open(f, 'w').write(uses + '\n' + re.sub(r'\bfn\s+main\s*\(', 'fn _model_main(', code) + '\nfn main() {\n' + t['extra'] + '\n}\n')
        c = run(['rustc', '--edition', '2021', '-A', 'warnings', '-O', '-o', f[:-3], f])
        if c.returncode == 0:
            bad, total = map(int, run([f[:-3]], timeout=120).stdout.split()); r['extra'] = dict(failed=bad, cases=total)
    OUT['llm'] = dict(model=MODEL, n=len(TASKS), rows=rows)

# ------------------------------------------------------------------ B. layout
if 'B' in PARTS:
    c = run(['rustc', '--edition', '2021', '-O', '-o', f'{B}/layout', f'{DD}/layout.rs']); assert c.returncode == 0, c.stderr
    OUT['layout'] = [l.split('\t') for l in run([f'{B}/layout']).stdout.strip().splitlines()]

# ------------------------------------------------------------------ C. borrow-checker gallery
if 'C' in PARTS:
    g = []
    for f in sorted(glob.glob(f'{DD}/borrow/*.rs')):
        c = run(['rustc', '--edition', '2024', '--out-dir', B, f])
        errs = [l for l in c.stderr.splitlines() if l.startswith('error[')]
        g.append(dict(file=os.path.basename(f), errors=errs, stderr=c.stderr))
    OUT['borrow'] = g

# ------------------------------------------------------------------ D. binary size and compile time
if 'D' in PARTS:
    def build(name, args, src, out):
        t0 = time.time(); c = run(args + ['-o', out, src]); dt = time.time() - t0
        assert c.returncode == 0, c.stderr
        return dict(name=name, secs=round(dt, 3), bytes=os.path.getsize(out))
    H = f'{DD}/hello.rs'; R = ['rustc', '--edition', '2021']
    rows = [build('Rust, debug', R, H, f'{B}/h_debug'), build('Rust, release (-O)', R + ['-O'], H, f'{B}/h_rel'),
            build('Rust, release, stripped', R + ['-O', '-C', 'strip=symbols'], H, f'{B}/h_strip'),
            build('Rust, opt-level=z, LTO, panic=abort, stripped', R + ['-C', 'opt-level=z', '-C', 'lto=fat', '-C', 'panic=abort', '-C', 'strip=symbols', '-C', 'codegen-units=1'], H, f'{B}/h_min'),
            build('C (clang -O2)', ['clang', '-O2'], f'{DD}/hello.c', f'{B}/h_c'),
            build('C (clang -O2), stripped', ['clang', '-O2', '-Wl,-x'], f'{DD}/hello.c', f'{B}/h_c2')]
    run(['strip', f'{B}/h_c2']); rows[-1]['bytes'] = os.path.getsize(f'{B}/h_c2')
    OUT['hello'] = rows
    sys.path.insert(0, DD); import mono_gen
    mono = []
    for n in (1, 5, 10, 20, 40):
        f = f'{B}/mono_{n}.rs'; mono_gen.write(f, n)
        r = build(f'{n} types', R + ['-O'], f, f'{B}/mono_{n}')
        syms = run(['nm', f'{B}/mono_{n}']).stdout
        r['work_fns'] = len(re.findall(r'4work17h', syms)); r['n'] = n
        mono.append(r)
    OUT['mono'] = mono

# ------------------------------------------------------------------ E. dependency sprawl of a web hello world
if 'E' in PARTS:
    W = f'{B}/web'; shutil.rmtree(W, ignore_errors=True); shutil.copytree(f'{DD}/web', W)
    env = dict(os.environ, CARGO_TARGET_DIR=f'{W}/target')
    lk = run(['cargo', 'generate-lockfile', '--offline'], cwd=W, env=env); assert lk.returncode == 0, lk.stderr
    res = {}
    for prof in ('debug', 'release'):
        shutil.rmtree(f'{W}/target', ignore_errors=True)
        t0 = time.time(); c = run(['cargo', 'build', '--offline', '-q'] + (['--release'] if prof == 'release' else []), cwd=W, env=env)
        assert c.returncode == 0, c.stderr; res[prof] = dict(secs=round(time.time() - t0, 1), bytes=os.path.getsize(f'{W}/target/{prof}/web49'))
    lock = open(f'{W}/Cargo.lock').read()
    pk = re.findall(r'\[\[package\]\]\nname = "([^"]+)"\nversion = "([^"]+)"', lock)
    tree = run(['cargo', 'tree', '--offline', '-e', 'normal,build', '--prefix', 'none'], cwd=W, env=env).stdout
    normal = sorted(set(l.split(' (')[0].strip() for l in tree.splitlines() if l.strip()))
    built = set(x.replace(' v', '|') for x in normal)  # crates compiled for this target (normal + build deps)
    src_roots = glob.glob(os.path.expanduser('~/.cargo/registry/src/*/'))
    per = []
    for n, v in pk:
        if n == 'web49' or f'{n}|{v}' not in built: continue
        d = next((f'{r}{n}-{v}' for r in src_roots if os.path.isdir(f'{r}{n}-{v}')), None)
        if not d: per.append(dict(name=n, version=v, missing=True)); continue
        loc = uns = 0
        for f in glob.glob(f'{d}/src/**/*.rs', recursive=True):
            s = open(f, errors='ignore').read(); loc += s.count('\n')
            uns += len(re.findall(r'\bunsafe\s*(\{|fn|impl|trait|extern)', s))
        per.append(dict(name=n, version=v, loc=loc, unsafe=uns))
    OUT['web'] = dict(build=res, lock_packages=len(pk) - 1, built_crates=len(per), crates=per,
                      with_unsafe=sum(1 for p in per if p.get('unsafe')), total_loc=sum(p.get('loc', 0) for p in per),
                      total_unsafe=sum(p.get('unsafe', 0) for p in per))

# ------------------------------------------------------------------ F. contention
if 'F' in PARTS:
    c = run(['rustc', '--edition', '2021', '-O', '-o', f'{B}/contention', f'{DD}/contention.rs']); assert c.returncode == 0, c.stderr
    runs = [list(map(float, l.split())) for l in run([f'{B}/contention']).stdout.split('\n') if l.strip()]
    OUT['contention'] = dict(threads=8, per_thread=2_000_000, runs=runs, best=[min(r[i] for r in runs) for i in range(3)])

json.dump(OUT, open(OUTF, 'w'), indent=1)
print('wrote', OUTF, 'parts', PARTS)
