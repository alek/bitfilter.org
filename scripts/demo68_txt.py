# Strip an HTML file to readable text with link targets (helper for gen68 research).
import sys, re, html
s = open(sys.argv[1], encoding='utf-8', errors='ignore').read()
s = re.sub(r'(?is)<(script|style|noscript|svg).*?</\1>', ' ', s)
s = re.sub(r'(?is)<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f' {m.group(2)} [{m.group(1)}] ', s)
s = re.sub(r'(?i)<(br|p|li|h\d|tr|div)[^>]*>', '\n', s)
s = re.sub(r'<[^>]+>', ' ', s)
s = html.unescape(s)
s = re.sub(r'[ \t]+', ' ', s); s = re.sub(r'\n\s*\n+', '\n', s)
print(s)
