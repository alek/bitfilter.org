# Count published CVEs per year in the CVE List (cvelistV5 bulk zip-in-zip), using the weaknesses
# assigned by the CNA and by CISA's ADP container, plus the description text.
# Usage: python3 -I cvecount.py ALL_ZIP_ZIP OUT_JSON
import io, json, re, sys, zipfile, collections
outer = zipfile.ZipFile(sys.argv[1])
inner = zipfile.ZipFile(io.BytesIO(outer.read(outer.namelist()[0])))
STACK_TXT = re.compile(r'stack[- ]based (buffer )?overflow|stack buffer overflow|overflow (of|on) the stack|stack-buffer-overflow', re.I)
C = collections.defaultdict(collections.Counter)
for name in inner.namelist():
    if not name.endswith('.json') or '/CVE-' not in name: continue
    try: d = json.loads(inner.read(name))
    except Exception: continue
    m = d.get('cveMetadata', {})
    if m.get('state') != 'PUBLISHED': continue
    y = (m.get('datePublished') or '')[:4]
    if not y.isdigit() or int(y) < 2016: continue
    cont = d.get('containers', {}); boxes = [cont.get('cna', {})] + cont.get('adp', [])
    cwes = set()
    for b in boxes:
        for pt in b.get('problemTypes', []):
            for de in pt.get('descriptions', []):
                if de.get('cweId'): cwes.add(de['cweId'])
    desc = ' '.join(x.get('value', '') for x in cont.get('cna', {}).get('descriptions', []) if x.get('lang', '').startswith('en'))
    c = C[y]; c['all'] += 1; c['with_cwe'] += bool(cwes)
    for w in ('CWE-121', 'CWE-122', 'CWE-787', 'CWE-120', 'CWE-119', 'CWE-125', 'CWE-416', 'CWE-79', 'CWE-89'):
        c[w] += w in cwes
    stack = 'CWE-121' in cwes or bool(STACK_TXT.search(desc))
    c['stack_any'] += stack
    c['memsafe'] += bool(cwes & {'CWE-121', 'CWE-122', 'CWE-787', 'CWE-120', 'CWE-119', 'CWE-125', 'CWE-416', 'CWE-415', 'CWE-476', 'CWE-190'})
out = {y: dict(C[y]) for y in sorted(C)}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
for y, c in out.items(): print(y, c['all'], 'cwe121', c['CWE-121'], 'stack_any', c['stack_any'], 'cwe787', c['CWE-787'], 'with_cwe', c['with_cwe'])
