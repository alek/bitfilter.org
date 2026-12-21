# Finds the HN comment id for an author whose comment contains a snippet: python3 scripts/demo78_cid.py author "snippet" ...
import json, sys, re, html, os
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo78_cache', 'thread.json')))
args = sys.argv[1:]
def walk(n):
    for c in n.get('children', []):
        yield c; yield from walk(c)
for au, sn in zip(args[::2], args[1::2]):
    hits = [c['id'] for c in walk(d) if c.get('author') == au and sn.lower() in html.unescape(c.get('text') or '').lower()]
    print(au, sn[:30], hits)
