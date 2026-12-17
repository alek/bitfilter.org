# Demonstrations for article 3.09 (programming languages for language-model authors).
#  A. A local 9B model (qwen3.5:9b through ollama, temperature 0, thinking off) writes 20 small functions in
#     Python and in Tern (scripts/tern.py), a toy language it has never seen, learned from a one-page spec.
#     Up to two repair rounds, with either structured diagnostics (code, location, expected/got, hint, failing
#     test) or bare ones ("does not compile" / "wrong answer"). Responses are cached in demo45_runs.json.
#  B. Token counts of the same reference programs in several surface syntaxes, under three tokenizers.
#  C. Exact enumeration on a toy model: how token-by-token grammar masking distorts the distribution
#     compared with the true conditional (grammar-aligned decoding).
# Usage: python3 scripts/demo45.py   (about 15 minutes the first time, seconds from cache)
import json, os, re, sys, time, ast, subprocess, itertools, math, urllib.request
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tern, demo45_tasks as T
MODEL = 'qwen3.5:9b'; CACHE = f'{HERE}/demo45_runs.json'
runs = json.load(open(CACHE)) if os.path.exists(CACHE) else {}

def chat(msgs):
    key = json.dumps(msgs, sort_keys=True)
    if key in runs: return runs[key]
    body = json.dumps({'model': MODEL, 'think': False, 'stream': False, 'messages': msgs,
                       'options': {'temperature': 0, 'seed': 7, 'num_predict': 700 if not any(m['role'] == 'assistant' for m in msgs) else 400, 'num_ctx': 8192}}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request('http://localhost:11434/api/chat', body, {'Content-Type': 'application/json'}), timeout=600))
    out = r['message']['content']; runs[key] = out
    json.dump(runs, open(CACHE, 'w')); return out

def extract(txt):
    m = re.findall(r'```[a-zA-Z]*\n(.*?)```', txt, re.S)
    if m: return max(m, key=len).strip()
    # an unclosed fence: drop the opening ```lang line (and a stray closing fence)
    return re.sub(r'^\s*```[a-zA-Z]*\s*\n', '', txt).replace('```', '').strip()

def run_py(src, name, args):
    prog = src + '\nimport json,sys\nprint(json.dumps(' + name + '(*json.loads(sys.argv[1]))))'
    try:
        p = subprocess.run([sys.executable, '-I', '-c', prog, json.dumps(args)], capture_output=True, text=True, timeout=10)
    except subprocess.TimeoutExpired: return None, {'error': 'timeout after 10 s'}
    if p.returncode: return None, {'error': (p.stderr.strip().splitlines() or ['error'])[-1][:300]}
    try: return json.loads(p.stdout.strip().splitlines()[-1]), None
    except Exception: return None, {'error': 'no output'}

def run_tn(src, name, args):
    try: return tern.run(src, name, args), None
    except tern.TernError as e: return None, e.diag()
    except RecursionError: return None, {'code': 'E_DEPTH', 'message': 'recursion too deep'}

def evaluate(lang, src, t):
    """Returns (status, feedback_rich, feedback_bare). status: pass / compile / wrong."""
    if lang == 'tern':
        try: tern.load(src)
        except tern.TernError as e: return 'compile', json.dumps(e.diag()), 'The program does not compile.'
    else:
        try: compile(src, '<llm>', 'exec')
        except SyntaxError as e: return 'compile', f'SyntaxError: {e.msg} at line {e.lineno}', 'The program does not compile.'
    for args, exp in t['tests']:
        got, err = (run_tn if lang == 'tern' else run_py)(src, t['name'], args)
        call = f"({t['name']} {' '.join(json.dumps(a) for a in args)})" if lang == 'tern' else f"{t['name']}({', '.join(json.dumps(a) for a in args)})"
        if err is not None:
            kind = 'compile' if lang == 'tern' and err.get('code') in ('E_MISSING',) else 'wrong'
            return kind, json.dumps({'test': call, 'runtime_error': err}), 'Wrong answer on a hidden test.'
        if got != exp:
            return 'wrong', json.dumps({'test': call, 'expected': exp, 'got': got}), 'Wrong answer on a hidden test.'
    return 'pass', None, None

def prompt(lang, t):
    if lang == 'python':
        return [{'role': 'user', 'content': f"Write a Python function `{t['py']}` that returns {t['desc']}. Use only the standard library. Reply with the code in one ```python block and nothing else."}]
    return [{'role': 'system', 'content': 'You write programs in the Tern language, specified below.\n\n' + tern.SPEC},
            {'role': 'user', 'content': f"Write a Tern definition (def {t['name']} {t['sig']} ...) that returns {t['desc']}. You may define helper functions. Reply with the code in one ``` block and nothing else."}]

def attempt(lang, t, mode, rounds=2):
    msgs = prompt(lang, t); hist = []
    for r in range(rounds + 1):
        reply = chat(msgs); src = extract(reply)
        st, rich, bare = evaluate(lang, src, t); hist.append({'status': st, 'src': src, 'feedback': rich if mode == 'rich' else bare})
        if st == 'pass' or r == rounds: break
        fb = rich if mode == 'rich' else bare
        msgs = msgs + [{'role': 'assistant', 'content': reply}, {'role': 'user', 'content': f'{fb}\nFix the program. Reply with the corrected code in one ``` block and nothing else.'}]
    return hist

def tokcounters():
    import tiktoken
    out = {'cl100k (GPT-4)': tiktoken.get_encoding('cl100k_base').encode, 'o200k (GPT-4o)': tiktoken.get_encoding('o200k_base').encode}
    try:
        from transformers import AutoTokenizer
        tk = AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B', local_files_only=True)
        out['Qwen2.5'] = lambda s: tk.encode(s)
    except Exception as e: print('no qwen tokenizer', e)
    return out

# Surface syntaxes generated from the Python reference ASTs (same program, different spelling).
def sexpr(n):
    if isinstance(n, ast.AST):
        fields = [sexpr(getattr(n, f)) for f in n._fields if f not in ('ctx', 'type_comment', 'kind', 'type_params') and getattr(n, f) not in (None, [])]
        return '(' + ' '.join([type(n).__name__] + fields) + ')'
    if isinstance(n, list): return '(' + ' '.join(sexpr(x) for x in n) + ')'
    return json.dumps(n) if isinstance(n, str) else str(n)
def jsonast(n):
    if isinstance(n, ast.AST):
        d = {'_': type(n).__name__}
        for f in n._fields:
            v = getattr(n, f)
            if f in ('ctx', 'type_comment', 'kind', 'type_params') or v in (None, []): continue
            d[f] = jsonast(v)
        return d
    if isinstance(n, list): return [jsonast(x) for x in n]
    return n
def minify(src):
    # one-space indentation and no blank lines: what an indentation-light dialect would cost
    lines = []
    for l in ast.unparse(ast.parse(src)).splitlines():
        k = len(l) - len(l.lstrip(' ')); lines.append(' ' * (k // 4) + l.lstrip(' '))
    return '\n'.join(lines)

def main():
    D = {'model': MODEL}
    # ---- A. generation experiment
    t0 = time.time(); res = {}
    for lang, mode in (('python', 'rich'), ('tern', 'rich'), ('tern', 'bare'), ('python', 'bare')):
        for t in T.TASKS:
            res[f'{lang}/{mode}/{t["name"]}'] = attempt(lang, t, mode)
        print(lang, mode, f'{time.time() - t0:.0f}s', flush=True)
    summ = {}
    for lang, mode in (('python', 'rich'), ('python', 'bare'), ('tern', 'rich'), ('tern', 'bare')):
        H = [res[f'{lang}/{mode}/{t["name"]}'] for t in T.TASKS]
        def passed(h, r): return any(x['status'] == 'pass' for x in h[:r + 1])
        summ[f'{lang}/{mode}'] = {'first': sum(passed(h, 0) for h in H), 'after1': sum(passed(h, 1) for h in H), 'after2': sum(passed(h, 2) for h in H),
                                  'compile_fail_first': sum(h[0]['status'] == 'compile' for h in H), 'wrong_first': sum(h[0]['status'] == 'wrong' for h in H)}
    D['gen'] = summ; D['n_tasks'] = len(T.TASKS)
    # error codes on first attempts in Tern
    codes = {}
    for t in T.TASKS:
        h = res[f'tern/rich/{t["name"]}'][0]
        if h['status'] != 'pass':
            try: c = json.loads(h['feedback']); c = c.get('code') or c.get('runtime_error', {}).get('code') or ('wrong answer' if 'expected' in c else 'runtime')
            except Exception: c = '?'
            codes[c] = codes.get(c, 0) + 1
    D['tern_first_errors'] = codes
    D['per_task'] = {t['name']: {k: [x['status'] for x in res[f'{k}/{t["name"]}']] for k in ('python/rich', 'tern/rich', 'tern/bare')} for t in T.TASKS}
    ex = res['tern/rich/' + next((t['name'] for t in T.TASKS if len(res[f'tern/rich/{t["name"]}']) > 1 and res[f'tern/rich/{t["name"]}'][-1]['status'] == 'pass'), T.TASKS[0]['name'])]
    D['repair_example'] = ex
    # ---- B. token counts
    TK = tokcounters(); D['tokenizers'] = list(TK)
    reps = {'Python': [t['ref_py'] for t in T.TASKS], 'Python, 1-space indent': [minify(t['ref_py']) for t in T.TASKS],
            'Tern (references)': [t['ref_tn'] for t in T.TASKS],
            'Python AST as S-expression': [sexpr(ast.parse(t['ref_py']).body) for t in T.TASKS],
            'Python AST as JSON': [json.dumps(jsonast(ast.parse(t['ref_py']).body), separators=(',', ':')) for t in T.TASKS]}
    D['tokens'] = {r: {k: int(sum(len(f(s)) for s in srcs)) for k, f in TK.items()} for r, srcs in reps.items()}
    D['chars'] = {r: sum(len(s) for s in srcs) for r, srcs in reps.items()}
    # tokens of the model's own passing solutions
    gen_tok = {}
    for lang in ('python', 'tern'):
        both = [t for t in T.TASKS if res[f'python/rich/{t["name"]}'][0]['status'] == 'pass' and res[f'tern/rich/{t["name"]}'][0]['status'] == 'pass']
        gen_tok[lang] = int(sum(len(TK['o200k (GPT-4o)'](res[f'{lang}/rich/{t["name"]}'][0]['src'])) for t in both))
    gen_tok['n'] = len(both); D['gen_tokens'] = gen_tok
    D['sexpr_example'] = sexpr(ast.parse(T.TASKS[0]['ref_py']).body)
    D['json_example'] = json.dumps(jsonast(ast.parse(T.TASKS[0]['ref_py']).body), separators=(',', ':'))
    # whitespace tokens: how many tokens of the Python references are pure whitespace
    enc = __import__('tiktoken').get_encoding('o200k_base')
    ws = tot = 0
    for t in T.TASKS:
        ids = enc.encode(t['ref_py']); tot += len(ids); ws += sum(1 for i in ids if enc.decode([i]).strip() == '')
    D['ws_share'] = ws / tot
    # ---- C. grammar-masked sampling vs the true conditional on a toy model
    rng = np.random.default_rng(3); V = ['(', ')', 'x', '$']; L = 8
    logits = rng.normal(0, 1.2, (len(V), len(V))); logits[:, 0] += 0.6; logits[:, 3] -= 0.4
    P = np.exp(logits); P /= P.sum(1, keepdims=True)       # bigram model: P[prev, next], prev 3 = start
    def prob(s):
        p, prev = 1.0, 3
        for c in s: p *= P[prev, c]; prev = c
        return p
    def gram(s):  # balanced parens, every pair non-empty, ends with $
        if not s or s[-1] != 3 or 3 in s[:-1]: return False
        d = 0; last = None
        for c in s[:-1]:
            if c == 0: d += 1
            elif c == 1:
                if d == 0 or last == 0: return False
                d -= 1
            last = c
        return d == 0 and len(s) > 1
    strings = [s for n in range(2, L + 1) for s in itertools.product(range(4), repeat=n) if gram(s)]
    pt = np.array([prob(s) for s in strings]); Z = pt.sum(); cond = pt / Z
    PRE = {s[:i] for s in strings for i in range(len(s) + 1)}   # exact: prefixes of grammatical strings
    def masked(s):   # token-by-token: renormalize over the tokens that keep the prefix viable
        q, prev = 1.0, 3
        for i, c in enumerate(s):
            ok = [v for v in range(4) if s[:i] + (v,) in PRE]
            row = P[prev, ok]; q *= P[prev, c] / row.sum(); prev = c
        return q
    qm = np.array([masked(s) for s in strings])
    top = np.argsort(-cond)[:5]
    D['gad'] = {'mass_grammatical': float(Z), 'n_strings': len(strings), 'tv': float(0.5 * np.abs(qm - cond).sum()),
                'kl_cond_masked': float(np.sum(cond * np.log(cond / qm))), 'masked_total': float(qm.sum()),
                'top': [{'s': ''.join(V[c] for c in strings[i][:-1]), 'cond': float(cond[i]), 'masked': float(qm[i])} for i in top],
                'mean_len_cond': float(sum(cond[i] * len(strings[i]) for i in range(len(strings)))),
                'mean_len_masked': float(sum(qm[i] * len(strings[i]) for i in range(len(strings))))}
    json.dump(D, open(f'{HERE}/demo45_out.json', 'w'), indent=1)
    print(json.dumps({k: D[k] for k in ('gen', 'tern_first_errors', 'tokens', 'gen_tokens', 'ws_share', 'gad')}, indent=1))

if __name__ == '__main__': main()
