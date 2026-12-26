# Print readable text from a cached HTML page (for reading sources): python3 scripts/demo89_text.py FILE [start] [n]
import re, sys, html
s = open(sys.argv[1], errors='ignore').read()
s = re.sub(r'(?is)<(script|style|svg|noscript)[^>]*>.*?</\1>', ' ', s)
t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)))
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
print(t[a:a + n])
