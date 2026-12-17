# Demonstrations for article 3.10 (code comprehension and software visualization). CPU only, about a minute.
#  A. Classic code metrics for every function in a slice of the Python 3.9 standard library: lines, McCabe
#     cyclomatic complexity, an approximation of SonarSource's cognitive complexity, Halstead volume, maximum
#     nesting, identifier length, and Spearman correlations between them.
#  B. Data for a treemap (packages and modules sized by lines, shaded by mean complexity) and a dependency
#     structure matrix of intra-package imports (asyncio).
#  C. Execution traces: how many line events, and how many tokens, a full trace of small programs takes,
#     compared with their source.
# Usage: python3 scripts/demo46.py   ->  scripts/demo46_out.json
import ast, os, sys, json, math, io, keyword, tokenize, collections
import numpy as np
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.dirname(os.__file__)
PKGS = ['asyncio', 'email', 'json', 'http', 'logging', 'unittest', 'xml', 'concurrent', 'importlib', 'urllib', 'multiprocessing', 'sqlite3', 'ctypes', 'html', 'collections']

BRANCH = (ast.If, ast.For, ast.While, ast.AsyncFor, ast.ExceptHandler, ast.With, ast.AsyncWith, ast.IfExp, ast.comprehension, ast.Assert)
def cyclomatic(fn):
    c = 1
    for n in ast.walk(fn):
        if isinstance(n, (ast.If, ast.For, ast.While, ast.AsyncFor, ast.ExceptHandler, ast.IfExp, ast.Assert)): c += 1
        elif isinstance(n, ast.comprehension): c += 1 + len(n.ifs)
        elif isinstance(n, ast.BoolOp): c += len(n.values) - 1
    return c

def cognitive(fn):
    """Approximation of SonarSource Cognitive Complexity: +1 per break in linear flow, plus nesting level for
    nested structures; boolean operator sequences +1 each; recursion not counted."""
    total = 0
    def visit(node, nest):
        nonlocal total
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
                visit(ch, nest + 1); continue
            if isinstance(ch, (ast.If, ast.For, ast.While, ast.AsyncFor, ast.IfExp)):
                is_elif = isinstance(ch, ast.If) and isinstance(node, ast.If) and node.orelse == [ch]
                total += 1 if is_elif else 1 + nest
                visit(ch, nest if is_elif else nest + 1); continue
            if isinstance(ch, ast.ExceptHandler):
                total += 1 + nest; visit(ch, nest + 1); continue
            if isinstance(ch, ast.BoolOp): total += 1
            if isinstance(ch, (ast.Break, ast.Continue)): total += 1
            visit(ch, nest)
    visit(fn, 0); return total

def max_nesting(fn):
    def d(node, k):
        best = k
        for ch in ast.iter_child_nodes(node):
            best = max(best, d(ch, k + 1 if isinstance(ch, BRANCH + (ast.Try,)) else k))
        return best
    return d(fn, 0)

def halstead(src):
    ops, opnds = collections.Counter(), collections.Counter()
    try: toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    except Exception: return None
    for t in toks:
        if t.type == tokenize.OP or (t.type == tokenize.NAME and keyword.iskeyword(t.string)): ops[t.string] += 1
        elif t.type in (tokenize.NAME, tokenize.NUMBER, tokenize.STRING): opnds[t.string] += 1
    n, N = len(ops) + len(opnds), sum(ops.values()) + sum(opnds.values())
    return N * math.log2(n) if n > 1 else 0.0

def functions(path):
    src = open(path, encoding='utf-8', errors='replace').read()
    try: tree = ast.parse(src)
    except SyntaxError: return src, []
    lines = src.splitlines(); out = []
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and hasattr(n, 'end_lineno'):
            body = '\n'.join(lines[n.lineno - 1:n.end_lineno])
            names = [x.id for x in ast.walk(n) if isinstance(x, ast.Name)] + [a.arg for a in ast.walk(n) if isinstance(a, ast.arg)]
            loc = sum(1 for l in lines[n.lineno - 1:n.end_lineno] if l.strip() and not l.strip().startswith('#'))
            hv = halstead(body.replace('\n' + ' ' * n.col_offset, '\n').lstrip())
            if hv is None: continue
            out.append(dict(loc=loc, cyclomatic=cyclomatic(n), cognitive=cognitive(n), halstead=hv, nesting=max_nesting(n),
                            idlen=float(np.mean([len(x) for x in names])) if names else 0.0, name=n.name))
    return src, out

def main():
    D = {}; rows = []; tree = {}
    for p in PKGS:
        base = os.path.join(LIB, p); tree[p] = {}
        for root, _, files in os.walk(base):
            if 'test' in root.split(os.sep): continue
            for f in files:
                if not f.endswith('.py'): continue
                path = os.path.join(root, f); src, fns = functions(path)
                mod = os.path.relpath(path, base)
                loc = sum(1 for l in src.splitlines() if l.strip() and not l.strip().startswith('#'))
                tree[p][mod] = {'loc': loc, 'cc': float(np.mean([x['cyclomatic'] for x in fns])) if fns else 1.0, 'nfun': len(fns)}
                for x in fns: x['pkg'] = p; rows.append(x)
    keys = ['loc', 'cyclomatic', 'cognitive', 'halstead', 'nesting', 'idlen']
    M = np.array([[r[k] for k in keys] for r in rows], float)
    rho = spearmanr(M).correlation
    D['n_functions'] = len(rows); D['n_modules'] = sum(len(v) for v in tree.values())
    D['n_lines'] = sum(m['loc'] for v in tree.values() for m in v.values())
    D['metric_keys'] = keys; D['spearman'] = [[float(x) for x in row] for row in rho]
    D['quantiles'] = {k: [float(np.percentile(M[:, i], q)) for q in (50, 90, 99)] + [float(M[:, i].max())] for i, k in enumerate(keys)}
    D['share_cc_le_3'] = float(np.mean(M[:, 1] <= 3)); D['share_cc_gt_10'] = float(np.mean(M[:, 1] > 10))
    top = sorted(rows, key=lambda r: -r['cognitive'])[:5]
    D['top_cognitive'] = [{k: r[k] for k in ('pkg', 'name', 'loc', 'cyclomatic', 'cognitive', 'nesting')} for r in top]
    # Partial: correlation of cyclomatic and cognitive with size removed (rank residuals against loc)
    from scipy.stats import rankdata
    R = np.column_stack([rankdata(M[:, i]) for i in range(len(keys))])
    def resid(y, x):
        b = np.polyfit(x, y, 1); return y - np.polyval(b, x)
    D['partial_cc_cog_given_loc'] = float(np.corrcoef(resid(R[:, 1], R[:, 0]), resid(R[:, 2], R[:, 0]))[0, 1])
    D['tree'] = tree
    # Dependency structure matrix: intra-package imports in asyncio
    base = os.path.join(LIB, 'asyncio'); mods = sorted(f[:-3] for f in os.listdir(base) if f.endswith('.py') and f != '__init__.py')
    dep = {m: set() for m in mods}
    for m in mods:
        t = ast.parse(open(os.path.join(base, m + '.py')).read())
        for n in ast.walk(t):
            if isinstance(n, ast.ImportFrom) and n.level == 1:
                if n.module and n.module in dep: dep[m].add(n.module)
                elif n.module is None:
                    for a in n.names:
                        if a.name in dep: dep[m].add(a.name)
    # order modules by dependency depth (topological levels) so a layered design shows as a lower triangle
    level = {}
    def lev(m, seen=()):
        if m in level: return level[m]
        if m in seen: return 0
        level[m] = 0; v = 1 + max([lev(x, seen + (m,)) for x in dep[m]] or [-1]); level[m] = v; return v
    for m in mods: lev(m)
    order = sorted(mods, key=lambda m: (level[m], m))
    idx = {m: i for i, m in enumerate(order)}
    edges = [(idx[a], idx[b]) for a in mods for b in dep[a]]
    up = sum(1 for i, j in edges if j > i)  # imports pointing "upward" in the layering (cycles)
    D['dsm'] = {'modules': order, 'edges': edges, 'n_edges': len(edges), 'upward': up}
    # Execution traces
    import tiktoken; enc = tiktoken.get_encoding('o200k_base')
    progs = {
     'insertion sort, 30 items': ('def isort(a):\n    for i in range(1, len(a)):\n        x = a[i]; j = i - 1\n        while j >= 0 and a[j] > x:\n            a[j + 1] = a[j]; j -= 1\n        a[j + 1] = x\n    return a\n', 'isort', [list(range(30, 0, -1))]),
     'fib by recursion, n=15': ('def fib(n):\n    return n if n < 2 else fib(n - 1) + fib(n - 2)\n', 'fib', [15]),
     'gcd, 1071 and 462': ('def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a\n', 'gcd', [1071, 462]),
     'word count, 200 words': ('def wc(text):\n    d = {}\n    for w in text.split():\n        d[w] = d.get(w, 0) + 1\n    return d\n', 'wc', [' '.join(['alpha', 'beta', 'gamma', 'delta'][i % 4] for i in range(200))]),
    }
    TR = {}
    for label, (src, fn, args) in progs.items():
        ns = {}; exec(compile(src, '<demo>', 'exec'), ns)
        events = []
        def tracer(frame, event, arg):
            if frame.f_code.co_filename == '<demo>':
                if event == 'line':
                    loc = {k: v for k, v in frame.f_locals.items() if isinstance(v, (int, str))}
                    events.append(f"{frame.f_lineno} {json.dumps(loc, sort_keys=True)}")
                return tracer
            return None
        sys.settrace(tracer)
        try: ns[fn](*args)
        finally: sys.settrace(None)
        trace_txt = '\n'.join(events)
        TR[label] = {'src_lines': src.count('\n'), 'src_tokens': len(enc.encode(src)), 'line_events': len(events),
                     'trace_tokens': len(enc.encode(trace_txt))}
    D['traces'] = TR
    json.dump(D, open(f'{HERE}/demo46_out.json', 'w'), indent=1)
    print(json.dumps({k: D[k] for k in ('n_functions', 'n_modules', 'n_lines', 'quantiles', 'share_cc_le_3', 'share_cc_gt_10', 'top_cognitive', 'partial_cc_cog_given_loc', 'traces')}, indent=1))
    print('spearman', keys); print(np.round(rho, 2)); print('dsm', D['dsm']['n_edges'], D['dsm']['upward'], len(order))

if __name__ == '__main__': main()
