# Search cached Wikipedia extracts (research aid): python3 scripts/demo89_wp.py FILEPATTERN REGEX [n]
import json, re, sys, glob
for f in sorted(glob.glob(sys.argv[1])):
    try: pages = json.load(open(f))['query']['pages']
    except Exception: print(f, 'unreadable'); continue
    for p in pages.values():
        t = p.get('extract') or ''
        hits = [t[max(0, m.start() - 220):m.end() + 220].replace('\n', ' ') for m in re.finditer(sys.argv[2], t)][: int(sys.argv[3]) if len(sys.argv) > 3 else 2]
        print('==', p.get('title'), len(t)); [print('  -', h) for h in hits]
