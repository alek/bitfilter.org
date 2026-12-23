# Prints readable text from a cached page (scripts/demo84_cache/pages/...): python3 scripts/demo84_text.py FILE [KEYWORD ...]
import re, sys, html
t = open(sys.argv[1], errors='ignore').read()
t = re.sub(r'<script.*?</script>|<style.*?</style>|<nav.*?</nav>|<footer.*?</footer>', '', t, flags=re.S)
x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
kw = sys.argv[2:]
if not kw: print(x[:12000])
else:
    for k in kw:
        for m in re.finditer(re.escape(k), x, re.I): print('...', x[max(0, m.start()-500):m.end()+700], '\n')
