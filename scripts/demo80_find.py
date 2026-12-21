# Finds NeurIPS 2026 papers by title fragment and prints id, decision, session and (if fetched) the abstract.
# Usage: python3 -I scripts/demo80_find.py "fragment" ["fragment" ...]
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo80_cache'
D = [x for x in json.load(open(f'{C}/neurips-2026.json'))['results'] if x['eventtype'] == 'Poster']
A = json.load(open(f'{C}/abstracts.json')) if os.path.exists(f'{C}/abstracts.json') else {}
for q in sys.argv[1:]:
    hits = [x for x in D if q.lower() in x['name'].lower()]
    for x in hits[:3]:
        au = ', '.join(a['fullname'] for a in (x.get('authors') or [])[:6]) + (' et al.' if len(x.get('authors') or []) > 6 else '')
        inst = '; '.join(sorted(set((a.get('institution') or '') for a in (x.get('authors') or []))))[:200]
        print(f"[{x['id']}] {x['name']} | {x.get('decision')} | {x.get('session')} | {au} | {inst}")
        ab = A.get(str(x['id']), {}).get('abstract')
        if ab: print('   ', ab)
    if not hits: print('NOT FOUND', q)
