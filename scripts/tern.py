# Tern: a toy programming language written for article 2.13 to test language-design choices for
# language-model authors. S-expression syntax (one way to write each form), mandatory type signatures,
# no loops or mutation (map/filter/fold/recursion only), fuel-bounded evaluation, and diagnostics as
# JSON objects with a code, a location, the offending form, expected/got types and a fix hint.
import json, sys

class TernError(Exception):
    def __init__(self, code, msg, node=None, expected=None, got=None, hint=None):
        super().__init__(msg); self.code, self.msg, self.node = code, msg, node
        self.expected, self.got, self.hint = expected, got, hint
    def diag(self):
        d = {'code': self.code, 'message': self.msg}
        if self.node is not None:
            d['at'] = f'line {self.node.pos[0]}, column {self.node.pos[1]}'; d['form'] = show_node(self.node)[:80]
        if self.expected is not None: d['expected'] = self.expected
        if self.got is not None: d['got'] = self.got
        if self.hint: d['hint'] = self.hint
        return d

class Node:
    __slots__ = ('kind', 'val', 'pos')
    def __init__(self, kind, val, pos): self.kind, self.val, self.pos = kind, val, pos

def show_node(n):
    if n.kind == 'list': return '(' + ' '.join(show_node(c) for c in n.val) + ')'
    if n.kind == 'str': return json.dumps(n.val)
    return str(n.val)

# ---------- reader ----------
def tokenize(src):
    toks, i, line, col = [], 0, 1, 1
    while i < len(src):
        c = src[i]
        if c == '\n': line += 1; col = 1; i += 1; continue
        if c.isspace(): i += 1; col += 1; continue
        if c == ';':
            while i < len(src) and src[i] != '\n': i += 1
            continue
        if c in '()':
            toks.append((c, None, (line, col))); i += 1; col += 1; continue
        if c == '"':
            j = i + 1; buf = ''
            while j < len(src) and src[j] != '"':
                if src[j] == '\\' and j + 1 < len(src): buf += {'n': '\n', 't': '\t'}.get(src[j + 1], src[j + 1]); j += 2
                else: buf += src[j]; j += 1
            if j >= len(src): raise TernError('E_PARSE', 'unterminated string literal', Node('sym', '"', (line, col)), hint='close the string with "')
            toks.append(('str', buf, (line, col))); col += j + 1 - i; i = j + 1; continue
        if c in "'`[]{}":
            raise TernError('E_SYNTAX', f'unexpected character {c}', Node('sym', c, (line, col)), hint="Tern has no quote, brackets or braces; write lists as (list Int 1 2) and the empty list as (list Int)")
        j = i
        while j < len(src) and not src[j].isspace() and src[j] not in '();"': j += 1
        w = src[i:j]
        try: toks.append(('int', int(w), (line, col)))
        except ValueError: toks.append(('sym', w, (line, col)))
        col += j - i; i = j
    return toks

def parse(src):
    toks = tokenize(src); stack = [[]]; opens = []
    for kind, v, pos in toks:
        if kind == '(': stack.append([]); opens.append(pos)
        elif kind == ')':
            if len(stack) == 1: raise TernError('E_PARSE', 'unexpected )', Node('sym', ')', pos), hint='remove this ) or add a matching ( earlier')
            items = stack.pop(); p = opens.pop(); stack[-1].append(Node('list', items, p))
        else: stack[-1].append(Node(kind, v, pos))
    if len(stack) > 1:
        p = opens[-1]
        raise TernError('E_PARSE', f'{len(stack) - 1} unclosed (', Node('sym', '(', p), hint=f'the innermost unclosed ( opens at line {p[0]}, column {p[1]}; add ) to close it')
    return stack[0]

# ---------- types ----------
def tshow(t):
    if isinstance(t, str): return t
    if t[0] == 'List': return f'(List {tshow(t[1])})'
    if t[0] == 'Fn': return '(Fn (' + ' '.join(tshow(a) for a in t[1]) + ') ' + tshow(t[2]) + ')'
    if t[0] == 'Var': return t[1]
def parse_type(n):
    if n.kind == 'sym' and n.val in ('Int', 'Bool', 'Str'): return n.val
    if n.kind == 'list' and n.val and n.val[0].kind == 'sym':
        h = n.val[0].val
        if h == 'List' and len(n.val) == 2: return ('List', parse_type(n.val[1]))
        if h == 'Fn' and len(n.val) == 3 and n.val[1].kind == 'list':
            return ('Fn', tuple(parse_type(a) for a in n.val[1].val), parse_type(n.val[2]))
    raise TernError('E_TYPE_SYNTAX', 'not a type', n, hint='types are Int, Bool, Str, (List T) or (Fn (T ...) R)')

A, B = ('Var', 'a'), ('Var', 'b')
BUILTINS = {
 '+': (('Int', 'Int'), 'Int'), '-': (('Int', 'Int'), 'Int'), '*': (('Int', 'Int'), 'Int'),
 'div': (('Int', 'Int'), 'Int'), 'mod': (('Int', 'Int'), 'Int'),
 '<': (('Int', 'Int'), 'Bool'), '<=': (('Int', 'Int'), 'Bool'), '>': (('Int', 'Int'), 'Bool'), '>=': (('Int', 'Int'), 'Bool'),
 '=': ((A, A), 'Bool'), '!=': ((A, A), 'Bool'),
 'and': (('Bool', 'Bool'), 'Bool'), 'or': (('Bool', 'Bool'), 'Bool'), 'not': (('Bool',), 'Bool'),
 'len': ((('List', A),), 'Int'), 'get': ((('List', A), 'Int'), A), 'rest': ((('List', A),), ('List', A)),
 'cons': ((A, ('List', A)), ('List', A)), 'append': ((('List', A), ('List', A)), ('List', A)),
 'range': (('Int', 'Int'), ('List', 'Int')),
 'map': ((('Fn', (A,), B), ('List', A)), ('List', B)),
 'filter': ((('Fn', (A,), 'Bool'), ('List', A)), ('List', A)),
 'fold': ((('Fn', (B, A), B), B, ('List', A)), B),
 'str-len': (('Str',), 'Int'), 'str-at': (('Str', 'Int'), 'Str'), 'str-cat': (('Str', 'Str'), 'Str'),
 'chars': (('Str',), ('List', 'Str')), 'join': ((('List', 'Str'),), 'Str'), 'show': (('Int',), 'Str'),
}
SPECIAL = ('if', 'let', 'fn', 'list', 'def')
# Hints for names models reach for from other languages (added after inspecting the first run's errors).
ALIASES = {'/': 'integer division is (div a b); remainder is (mod a b)', '%': 'remainder is (mod a b)', '//': 'integer division is (div a b)',
 '==': 'equality is (= a b)', 'let*': 'let is already sequential: (let ((x e1) (y e2)) body)', 'lambda': 'anonymous functions are (fn ((x Int)) Int body)',
 'define': 'definitions are (def name ((x T) ...) R body)', 'nil': 'the empty list is (list Int)', 'null': 'the empty list is (list Int)',
 'car': 'the first element is (get xs 0)', 'cdr': 'all but the first is (rest xs)', 'head': 'the first element is (get xs 0)', 'tail': 'all but the first is (rest xs)',
 'length': 'use (len xs) for lists and (str-len s) for strings', 'max': 'there is no max: use (if (> a b) a b)', 'min': 'there is no min: use (if (< a b) a b)',
 'cond': 'there is no cond: nest (if c a b)', 'else': 'if takes exactly three parts: (if cond then else)', 'reverse': 'there is no reverse: use fold with cons',
 'sum': 'there is no sum: use (fold (fn ((a Int) (x Int)) Int (+ a x)) 0 xs)', 'str': 'convert Int to Str with (show n)', 'set!': 'there is no assignment'}

def unify(p, t, s):
    if isinstance(p, tuple) and p[0] == 'Var':
        if p[1] in s: return s[p[1]] == t
        s[p[1]] = t; return True
    if isinstance(p, str) or isinstance(t, str): return p == t
    if p[0] != t[0]: return False
    if p[0] == 'List': return unify(p[1], t[1], s)
    if p[0] == 'Fn': return len(p[1]) == len(t[1]) and all(unify(x, y, s) for x, y in zip(p[1], t[1])) and unify(p[2], t[2], s)
def subst(p, s):
    if isinstance(p, str): return p
    if p[0] == 'Var': return s.get(p[1], p)
    if p[0] == 'List': return ('List', subst(p[1], s))
    return ('Fn', tuple(subst(x, s) for x in p[1]), subst(p[2], s))

def check(e, env):
    if e.kind == 'int': return 'Int'
    if e.kind == 'str': return 'Str'
    if e.kind == 'sym':
        if e.val in ('true', 'false'): return 'Bool'
        if e.val in env: return env[e.val]
        alias = ALIASES.get(e.val)
        if alias: raise TernError('E_UNBOUND', f'unknown name `{e.val}`', e, hint=alias)
        near = sorted(k for k in list(env) + list(BUILTINS) if k[:1] == e.val[:1])[:6]
        raise TernError('E_UNBOUND', f'unknown name `{e.val}`', e, hint=('names in scope starting alike: ' + ', '.join(near)) if near else 'define it with let, a parameter or def')
    if not e.val: raise TernError('E_SYNTAX', 'empty form ()', e)
    h = e.val[0]; args = e.val[1:]
    if h.kind == 'sym' and h.val == 'if':
        if len(args) != 3: raise TernError('E_ARITY', '`if` takes exactly 3 parts: (if cond then else)', e)
        c = check(args[0], env)
        if c != 'Bool': raise TernError('E_TYPE', 'condition of `if` must be Bool', args[0], 'Bool', tshow(c))
        t1, t2 = check(args[1], env), check(args[2], env)
        if t1 != t2: raise TernError('E_TYPE', 'branches of `if` have different types', e, tshow(t1), tshow(t2), 'both branches must have the same type')
        return t1
    if h.kind == 'sym' and h.val == 'let':
        if len(args) != 2 or args[0].kind != 'list': raise TernError('E_SYNTAX', 'expected (let ((name expr) ...) body)', e)
        env2 = dict(env)
        for b in args[0].val:
            if b.kind != 'list' or len(b.val) != 2 or b.val[0].kind != 'sym': raise TernError('E_SYNTAX', 'a let binding is (name expr)', b)
            env2[b.val[0].val] = check(b.val[1], env2)
        return check(args[1], env2)
    if h.kind == 'sym' and h.val == 'fn':
        if len(args) != 3 or args[0].kind != 'list': raise TernError('E_SYNTAX', 'expected (fn ((x T) ...) R body)', e)
        ps = params(args[0]); r = parse_type(args[1]); env2 = dict(env); env2.update(ps)
        bt = check(args[2], env2)
        if bt != r: raise TernError('E_TYPE', 'fn body does not have the declared return type', args[2], tshow(r), tshow(bt))
        return ('Fn', tuple(ps.values()), r)
    if h.kind == 'sym' and h.val == 'list':
        if not args: raise TernError('E_SYNTAX', '`list` needs an element type first: (list Int 1 2 3)', e)
        try: et = parse_type(args[0])
        except TernError: raise TernError('E_SYNTAX', '`list` must start with the element type', args[0], 'a type such as Int', show_node(args[0]), 'write (list Int 1 2 3), or (list Int) for an empty list')
        for x in args[1:]:
            t = check(x, env)
            if t != et: raise TernError('E_TYPE', 'list element has the wrong type', x, tshow(et), tshow(t))
        return ('List', et)
    if h.kind == 'sym' and h.val in BUILTINS and h.val not in env:
        ps, r = BUILTINS[h.val]
        if len(args) != len(ps): raise TernError('E_ARITY', f'`{h.val}` takes {len(ps)} argument(s), got {len(args)}', e, hint='nest calls for more operands, e.g. (+ a (+ b c))' if h.val in '+*' else None)
        s = {}
        for i, (p, x) in enumerate(zip(ps, args)):
            t = check(x, env)
            if not unify(p, t, s): raise TernError('E_TYPE', f'argument {i + 1} of `{h.val}` has the wrong type', x, tshow(subst(p, s)), tshow(t))
        return subst(r, s)
    ft = check(h, env)
    if not (isinstance(ft, tuple) and ft[0] == 'Fn'): raise TernError('E_NOT_FN', 'calling something that is not a function', h, 'a function', tshow(ft))
    if len(args) != len(ft[1]): raise TernError('E_ARITY', f'function takes {len(ft[1])} argument(s), got {len(args)}', e)
    for i, (p, x) in enumerate(zip(ft[1], args)):
        t = check(x, env)
        if t != p: raise TernError('E_TYPE', f'argument {i + 1} has the wrong type', x, tshow(p), tshow(t))
    return ft[2]

def params(n):
    ps = {}
    for p in n.val:
        if p.kind != 'list' or len(p.val) != 2 or p.val[0].kind != 'sym': raise TernError('E_SYNTAX', 'a parameter is (name Type)', p)
        ps[p.val[0].val] = parse_type(p.val[1])
    return ps

def load(src):
    """Parse and type-check a program. Returns {name: (params, rettype, body)}."""
    forms = parse(src); defs = {}; env = {}
    for f in forms:
        if not (f.kind == 'list' and len(f.val) == 5 and f.val[0].kind == 'sym' and f.val[0].val == 'def' and f.val[1].kind == 'sym' and f.val[2].kind == 'list'):
            raise TernError('E_TOPLEVEL', 'top level may only contain (def name ((x T) ...) R body)', f)
        name = f.val[1].val; ps = params(f.val[2]); r = parse_type(f.val[3])
        defs[name] = (list(ps), r, f.val[4]); env[name] = ('Fn', tuple(ps.values()), r)
    for f in forms:
        name = f.val[1].val; ps = params(f.val[2]); env2 = dict(env); env2.update(ps)
        bt = check(f.val[4], env2); r = defs[name][1]
        if bt != r: raise TernError('E_TYPE', f'body of `{name}` does not have its declared return type', f.val[4], tshow(r), tshow(bt))
    return defs

# ---------- evaluator ----------
class Closure:
    def __init__(self, ps, body, env): self.ps, self.body, self.env = ps, body, env

class Machine:
    def __init__(self, defs, fuel=2_000_000, depth=3000):
        self.defs, self.fuel, self.maxdepth, self.depth = defs, fuel, depth, 0
        self.glob = {k: Closure(v[0], v[2], None) for k, v in defs.items()}
    def tick(self, e):
        self.fuel -= 1
        if self.fuel < 0: raise TernError('E_FUEL', 'ran out of fuel (2,000,000 steps): probably unbounded recursion', e, hint='check that every recursive call moves toward a base case')
    def apply(self, f, vals, e):
        if callable(f): return f(*vals)
        self.depth += 1
        if self.depth > self.maxdepth: raise TernError('E_DEPTH', 'recursion deeper than 3000 calls', e, hint='use fold or map instead of deep recursion, or check the base case')
        env = dict(f.env or {}); env.update(zip(f.ps, vals))
        try: return self.ev(f.body, env)
        finally: self.depth -= 1
    def ev(self, e, env):
        self.tick(e)
        k = e.kind
        if k == 'int' or k == 'str': return e.val
        if k == 'sym':
            if e.val == 'true': return True
            if e.val == 'false': return False
            if e.val in env: return env[e.val]
            return self.glob[e.val]
        h = e.val[0]; args = e.val[1:]; hv = h.val if h.kind == 'sym' else None
        if hv == 'if': return self.ev(args[1] if self.ev(args[0], env) else args[2], env)
        if hv == 'let':
            env2 = dict(env)
            for b in args[0].val: env2[b.val[0].val] = self.ev(b.val[1], env2)
            return self.ev(args[1], env2)
        if hv == 'fn': return Closure(list(params(args[0])), args[2], env)
        if hv == 'list': return [self.ev(x, env) for x in args[1:]]
        if hv in BUILTINS and hv not in env: return self.builtin(hv, [self.ev(x, env) for x in args], e)
        return self.apply(self.ev(h, env), [self.ev(x, env) for x in args], e)
    def builtin(self, op, v, e):
        def need(c, msg, hint=None):
            if not c: raise TernError('E_RUNTIME', msg, e, hint=hint)
        if op == '+': return v[0] + v[1]
        if op == '-': return v[0] - v[1]
        if op == '*': return v[0] * v[1]
        if op in ('div', 'mod'):
            need(v[1] != 0, 'division by zero'); return v[0] // v[1] if op == 'div' else v[0] % v[1]
        if op == '<': return v[0] < v[1]
        if op == '<=': return v[0] <= v[1]
        if op == '>': return v[0] > v[1]
        if op == '>=': return v[0] >= v[1]
        if op == '=': return v[0] == v[1]
        if op == '!=': return v[0] != v[1]
        if op == 'and': return v[0] and v[1]
        if op == 'or': return v[0] or v[1]
        if op == 'not': return not v[0]
        if op == 'len': return len(v[0])
        if op == 'get':
            need(0 <= v[1] < len(v[0]), f'index {v[1]} out of range for a list of length {len(v[0])}', 'indices run from 0 to (- (len xs) 1)'); return v[0][v[1]]
        if op == 'rest': need(len(v[0]) > 0, 'rest of an empty list', 'test (= (len xs) 0) first'); return v[0][1:]
        if op == 'cons': return [v[0]] + v[1]
        if op == 'append': return v[0] + v[1]
        if op == 'range': need(v[1] - v[0] <= 1_000_000, 'range too large'); return list(range(v[0], v[1]))
        if op == 'map': return [self.apply(v[0], [x], e) for x in v[1]]
        if op == 'filter': return [x for x in v[1] if self.apply(v[0], [x], e)]
        if op == 'fold':
            acc = v[1]
            for x in v[2]: acc = self.apply(v[0], [acc, x], e)
            return acc
        if op == 'str-len': return len(v[0])
        if op == 'str-at':
            need(0 <= v[1] < len(v[0]), f'index {v[1]} out of range for a string of length {len(v[0])}'); return v[0][v[1]]
        if op == 'str-cat': return v[0] + v[1]
        if op == 'chars': return list(v[0])
        if op == 'join': return ''.join(v[0])
        if op == 'show': return str(v[0])

def run(src, fname, args):
    sys.setrecursionlimit(100000)
    defs = load(src)
    if fname not in defs: raise TernError('E_MISSING', f'no function named `{fname}` was defined', hint=f'define (def {fname} ...)')
    m = Machine(defs)
    return m.apply(m.glob[fname], list(args), defs[fname][2])

SPEC = r"""Tern is a small typed functional language. A program is a sequence of top-level definitions:
  (def name ((param Type) ...) ReturnType body)
Types: Int, Bool, Str, (List T), (Fn (T ...) R). Every parameter and return type must be written.
Expressions (prefix notation, every form in parentheses, no infix operators):
  literals: 42  -7  true  false  "text"
  (if cond then else)                       ; all three parts required; both branches same type
  (let ((x expr) (y expr)) body)            ; sequential bindings, later ones may use earlier ones
  (fn ((x Int)) Int body)                   ; anonymous function with typed parameters and return type
  (list Int 1 2 3)  (list Int)              ; list literal: the element type comes first, then elements
  (f a b)                                   ; call a defined function or a fn value
Built-in operations (fixed number of arguments):
  (+ a b) (- a b) (* a b) (div a b) (mod a b)       Int Int -> Int (div and mod round toward minus infinity)
  (< a b) (<= a b) (> a b) (>= a b)                 Int Int -> Bool
  (= a b) (!= a b)                                  same type -> Bool
  (and a b) (or a b) (not a)                        Bool
  (len xs) (get xs i) (rest xs)                     length; element at index i from 0; all but the first
  (cons x xs) (append xs ys) (range a b)            prepend; concatenate; the Ints a, a+1, ..., b-1
  (map f xs) (filter f xs) (fold f init xs)         fold calls (f acc x) for each x from left to right
  (str-len s) (str-at s i) (str-cat s t)            string length; one-character string at index i; concatenation
  (chars s) (join xs) (show n)                      Str -> (List Str); (List Str) -> Str; Int -> Str
There are no loops, no assignment and no other built-ins: use recursion, map, filter and fold.
Comments start with ; and run to the end of the line.
Example:
(def sum_list ((xs (List Int))) Int
  (fold (fn ((acc Int) (x Int)) Int (+ acc x)) 0 xs))
(def evens ((n Int)) (List Int)
  (filter (fn ((x Int)) Bool (= (mod x 2) 0)) (range 0 n)))
(def count_down ((n Int)) (List Int)
  (if (<= n 0) (list Int) (cons n (count_down (- n 1)))))"""

if __name__ == '__main__':
    src = open(sys.argv[1]).read()
    try: print(run(src, sys.argv[2], json.loads(sys.argv[3])))
    except TernError as err: print(json.dumps(err.diag(), indent=1))
