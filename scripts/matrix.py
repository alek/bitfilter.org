import json, subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
CFG = {
 'none': 'clang -O2 -fno-stack-protector -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0',
 'canary': 'clang -O2 -fstack-protector-strong -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0',
 'canary+fortify2': 'clang -O2 -fstack-protector-strong -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=2',
 'canary+fortify3': 'clang -O2 -fstack-protector-strong -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=3',
 'fortify3 only': 'clang -O2 -fno-stack-protector -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=3',
 'gcc fortify3 only': 'gcc-15 -O2 -fno-stack-protector -D_FORTIFY_SOURCE=3',
 'bounds trap': 'clang -O2 -fstack-protector-strong -fsanitize=bounds -fsanitize-trap=bounds',
 'asan': 'clang -O1 -g -fsanitize=address -fno-omit-frame-pointer',
 'gcc hardened': 'gcc-15 -O2 -fstack-protector-strong -D_FORTIFY_SOURCE=3 -fstack-clash-protection',
}
CASES = ['strcpy', 'memcpy', 'off by one', 'byte loop', 'far index', 'struct field', 'sprintf', 'over-read', 'read()', 'VLA memcpy']
res = {}
for name, cc in CFG.items():
    exe = f'{D}/bin_{name.replace(" ", "_").replace("+", "_")}'
    p = subprocess.run(f'{cc} -w -o {exe} {D}/cases.c', shell=True, capture_output=True, text=True)
    if p.returncode: res[name] = {'compile_error': p.stderr[-400:]}; print(name, 'COMPILE FAIL', p.stderr[-300:]); continue
    row = {}
    for i, case in enumerate(CASES):
        q = subprocess.run([exe, str(i), '64'], capture_output=True, text=True, timeout=30, env={**os.environ, 'ASAN_OPTIONS': 'detect_stack_use_after_return=0'})
        err, out, rc = q.stderr, q.stdout, q.returncode
        if 'AddressSanitizer' in err: o = 'asan'
        elif 'stack_chk' in err or 'stack smashing' in err or 'stack buffer overflow' in err.lower(): o = 'canary'
        elif 'buffer overflow detected' in err or ('chk' in err and 'fail' in err): o = 'fortify'
        elif rc in (-5, -4, 133, 132): o = 'trap'
        elif rc == -6: o = 'abort'
        elif rc in (-11, -10): o = 'crash'
        elif 'returned 1' in out and i == 5: o = 'silent: field overwritten'
        elif 'returned' in out: o = 'silent'
        else: o = f'rc {rc}'
        row[case] = o; print(f'{name:16s} {case:12s} {o:26s} rc={rc} {err.strip()[:90]!r}')
    res[name] = row
json.dump(res, open(f'{D}/matrix.json', 'w'), indent=1)
