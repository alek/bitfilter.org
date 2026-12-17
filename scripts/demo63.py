# Demonstrations for article 5.03 (hacker zines). Three small corpus studies, all public index pages only:
# 1. Phrack tables of contents (phrack.org issue pages, titles and release dates only; no article bodies).
# 2. The e-zine index of textfiles.com/magazines/ (names and year ranges).
# 3. Wayback Machine CDX: distinct capture days per year for eleven hacker sites.
# Run with --fetch to re-download (about 3 minutes, ~160 polite requests); otherwise it re-derives
# scripts/demo63_out.json from the cached scripts/demo63_phrack_toc.json.
import re, sys, json, time, html, subprocess, collections, datetime, os
HERE = os.path.dirname(os.path.abspath(__file__))
def get(u):
    return subprocess.run(['curl', '-sL', '-m', '30', u], capture_output=True).stdout.decode('utf-8', 'ignore')
def crawl_phrack():
    out = {}
    for n in range(1, 74):
        s = get(f'https://phrack.org/issues/{n}/1')
        m = re.search(r'location.replace\("([^"]+)', s)
        if m: s = get('https://phrack.org' + m.group(1))
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'(?s)<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', s)))
        d = re.search(r'Release date : (\d{4}-\d{2}-\d{2})', t)
        toc = [html.unescape(b).strip() for a, b in re.findall(rf'href="(/issues/{n}/[^"]+)#article"[^>]*>([^<]*)', s)]
        out[str(n)] = {'date': d.group(1) if d else None, 'toc': toc}
        time.sleep(0.7)
    return out
def crawl_textfiles():
    s = get('http://textfiles.com/magazines/'); rows = []
    for r in re.findall(r'<TR.*?</TR>', s, re.S | re.I):
        c = [re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', x))).strip() for x in re.findall(r'<TD.*?>(.*?)</TD>', r, re.S | re.I)]
        if len(c) >= 2 and c[0]:
            m = re.search(r'\((\d{4})', c[-1]); rows.append((c[0], c[-1], int(m.group(1)) if m else None))
    return rows
SITES = ['neworder.box.sk', 'phrack.org', 'textfiles.com', 'attrition.org', 'l0pht.com', 'hackernews.com', 'w00w00.org',
         'uninformed.org', 'packetstormsecurity.org', 'pagedout.institute', 'tmpout.sh']
def crawl_wayback():
    res = {}
    for d in SITES:
        ts = [l.strip() for l in get(f'https://web.archive.org/cdx/search/cdx?url={d}/&fl=timestamp&collapse=timestamp:8&filter=statuscode:200').splitlines() if l[:4].isdigit()]
        c = collections.Counter(int(t[:4]) for t in ts)
        res[d] = {'first': ts[0][:8] if ts else None, 'last': ts[-1][:8] if ts else None, 'days': len(ts), 'by_year': dict(sorted(c.items()))}
        time.sleep(3)
    return res
cats=[('culture',r'world news|pro-?phile|loopback|line ?noise|index|intro|phrack (inc|xvii)|phrack (v|issue)|history|scene|underground|interview|editorial|conference|summercon|hohocon|defcon|def con|\bhope\b|congress|busted|arrest|raid|trial|manifesto|conscience|letter|rant|ethic|anonymous|fall of|preview|life & times|tribute|memoriam|obituar|review|journey|story|stories|files|\blaw|legal|secret service|fbi|sundevil|e911|apt down|big brother|social engineering|novice|postal inspection|concerning hackers|consensual realities|in living computer|open barn|technical revolution|\bpwn\b|pirates|portrait|profile|spotlight|knight line|saga|parody|bust|acronym|glossary|new users|timeline|cyberpunk|ho ho|startalk|goodbye|making of a hacker|guttman|metal shop|royal court|discussion|occult|elite|weeniefest|cfp|moeller|gordon v|markey|hearing|freedom of information|sting'),
        ('anarchy',r'flame|camaro|blackjack|lie detector|bomb|gun|weapon|explos|tnt|methamph|lock|combat|shock|lighter|blowgun|false identification|obstacle|napalm|thermite|fuse|smoke|credit card|carding|fraud'),
        ('exploitation',r'exploit|overflow|heap|kernel|shellcode|rootkit|malloc|format string|\brop\b|return-into|return into|jit|sandbox|hypervisor|vm escape|use-after|race condition|bypass|aslr|\bcet\b|fuzz|firmware|bootloader|baseband|symbolic|binary|debug|elf|reverse|compiler|backdoor|virus|worm|polymorph|injection|smashing|stack|memory|patch|vulnerab|attack|bug|hook|trojan|payload|malware|obfuscat|emulat'),
        ('telephony',r'phone|telco|telephon|pbx|bell|phreak|cellular|\bess\b|switch|payphone|\bbox|cosmos|voice ?mail|centrex|\bsms\b|gsm|pager|\bdial|\bwats|ss7|sprint|\bmci\b|at&t|trunk|lineman|operator|\bloop|dms|isdn|number identification|\bnpa\b|intercept|signal|ringback|long distance|tmc|pact|busy line|toll|cnis|cnas|\banac|wiretap|radio|cellular|\bcell\b|ani\b|caller|digital multiplexing|non-published|common carrier|western union|telesis|auto-answer|fmt-150|5ess|\bss\d'),
        ('systems',r'rsts|primos|vms|\bdec|unix|vax|ibm|compuserve|network|x\.25|tymnet|telenet|internet|tcp|\bip\b|cgi|web|linux|windows|irc|password|login|crypt|cipher|hash|random|steganograph|firewall|router|bsd|solaris|nt\b|protocol|dns|ssh|ssl|tls|wireless|802\.11|bluetooth|scan|sniff|database|sql|php|java|mac ?os|ios|android|cloud|container|ai\b|llm|model|agent|gpu|fpga|hardware|usb|smart|card|atm|automatic teller|satellite|tv|cable|gps|rfid|car\b|scada|plc|printer|sysuaf|information-america|investigation|ncsc|rolm|novell|netware|bitnet|vm/cms|aos|xray|bbs|wwiv|osl|gtn|cyber systems|hp2000|cdc|tty|modem|vos|datapac|fedix|information service|credit report|trw|trans-union|social security|visanet|bank|electronic fund|boot tracing|data tapping|converter|dcl')]

def cat(t):
    tl = t.lower()
    for c, r in cats:
        if re.search(r, tl): return c
    return 'other'
ERAS = [('1985–89', 1985, 1989), ('1990–94', 1990, 1994), ('1995–99', 1995, 1999), ('2000–05', 2000, 2005), ('2007–16', 2007, 2016), ('2021–26', 2021, 2026)]
def eras(P):
    res = []
    for name, a, b in ERAS:
        c = collections.Counter(); ni = 0
        for v in P.values():
            if a <= int(v['date'][:4]) <= b:
                ni += 1
                for t in v['toc']: c[cat(t)] += 1
        s = sum(c.values())
        res.append({'era': name, 'issues': ni, 'articles': s, 'per_issue': round(s / ni, 1), **{k: round(100 * c[k] / s) for k in ['culture', 'telephony', 'anarchy', 'systems', 'exploitation', 'other']}})
    return res
if __name__ == '__main__':
    toc_path = f'{HERE}/demo63_phrack_toc.json'; out_path = f'{HERE}/demo63_out.json'
    old = json.load(open(out_path)) if os.path.exists(out_path) else {}
    if '--fetch' in sys.argv:
        P = crawl_phrack(); json.dump(P, open(toc_path, 'w'), indent=0)
        mags = crawl_textfiles(); wb = crawl_wayback()
        c = collections.Counter(y for *_, y in mags if y and y >= 1980)
        old['textfiles'] = {'series': len(mags), 'dated': sum(1 for *_, y in mags if y), 'start_years': dict(sorted(c.items())), 'start_1993_94': c[1993] + c[1994]}
        old['wayback'] = wb
    P = json.load(open(toc_path))
    ds = [datetime.date.fromisoformat(P[str(i)]['date']) for i in range(1, 74)]
    gap = [(ds[i] - ds[i - 1]).days for i in range(1, 73)]
    old['phrack'] = {'issues': len(P), 'entries': sum(len(v['toc']) for v in P.values()), 'eras': eras(P),
                     'median_gap_1_56': sorted(gap[:55])[27], 'median_gap_57_73': sorted(gap[55:])[8],
                     'max_gap': max(gap), 'max_gap_issue': gap.index(max(gap)) + 2, 'dates': {k: v['date'] for k, v in P.items()}}
    json.dump(old, open(out_path, 'w'), indent=1, ensure_ascii=False)
    for e in old['phrack']['eras']: print(e)
