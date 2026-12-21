# Extracts readable text from a cached HTML page (used to read NeurIPS blog posts): python3 -I demo80_text.py FILE
import sys, re, html
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
m = re.search(r'<article.*?</article>', s, re.S) or re.search(r'<main.*?</main>', s, re.S)
s = m.group(0) if m else s
s = re.sub(r'<(script|style|noscript)[^>]*>.*?</\1>', ' ', s, flags=re.S)
s = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f'{m.group(2)} [{m.group(1)}]', s, flags=re.S)
s = re.sub(r'<(br|p|li|h\d|tr|div)[^>]*>', '\n', s)
s = re.sub(r'<[^>]+>', ' ', s)
s = html.unescape(s)
s = re.sub(r'[ \t]+', ' ', s); s = re.sub(r'\n\s*\n+', '\n', s)
print(s.strip())
