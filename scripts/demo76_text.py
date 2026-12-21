# Prints the readable text of a cached HTML page (helper for reading sources while writing article 6.04).
import re, html, sys
t = open(sys.argv[1], errors='ignore').read()
t = re.sub(r'<script.*?</script>|<style.*?</style>|<nav.*?</nav>|<footer.*?</footer>', '', t, flags=re.S)
t = html.unescape(re.sub(r'<[^>]+>', ' ', t)); t = re.sub(r'[ \t]+', ' ', t); t = re.sub(r'\n\s*\n+', '\n', t)
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; b = int(sys.argv[3]) if len(sys.argv) > 3 else 8000
print(t[a:a + b])
