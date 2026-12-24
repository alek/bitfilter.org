# Priorities, settled and open questions, open problems, assessment, glossary, reading list and colophon of
# article 6.11, run from gen84.py.

table('Priorities for defenders, 2027', ['Priority', 'Why, from the 2026 evidence', 'First move', 'Measure of success'], [
 ['Know and shrink the internet-facing edge', f"Edge devices {K['edge_total']} of {KN:,} KEV entries; state actors enter there (Parts 2, 7)", 'Inventory; management interfaces off the internet; retire end-of-life devices', 'Exposed services, and days to patch them'],
 ['Patch by exploitation, not severity', f"Median {yr(2026)['median_lag_fresh']:.0f} days from CVE to KEV for new bugs; EPSS beats CVSS (Part 2)", 'KEV and exposure first, then EPSS; '+ a('BOD 26-04', BOD2604) + '-style tiers', 'Time from KEV listing to fix'],
 ['Phishing-resistant sign-in for administrators', 'Token theft and AiTM phishing are routine (Part 5)', 'Passkeys or security keys for privileged accounts; block device-code flow', 'Share of privileged accounts with phishing-resistant MFA'],
 ['Treat integrations as credentials', a('Drift', DRIFT) + ' tokens opened hundreds of tenants', 'Inventory OAuth grants; least privilege; revocation drill', 'Grants reviewed per quarter'],
 ['Harden the build and dependency path', a('Shai-Hulud', SHAIHULUD) + '; 80% of npm malware unevasive', 'Pinned versions, adoption delay, no install scripts, short-lived CI credentials', 'Time to rotate after a dependency compromise'],
 ['Rehearse recovery', 'Payment rates fall where backups work (Part 4)', 'Offline backups; restore tests; extortion playbook', 'Measured restore time'],
 ['New code in memory-safe languages', a('Android', ANDROID_RUST) + ': structural results', 'Policy for new components; hardened allocators for the rest', 'Memory-safety share of own vulnerabilities'],
 ['Put agents behind deterministic checks', a('ALERT-BENCH', ALERTBENCH) + ': 40% of attack alerts missed', 'Narrow tools; no model-only dismissals; injection testing', 'Missed-detection rate on own incidents'],
 ['Start the cryptographic inventory', 'Self-hosted mail and VPNs lag (Part 10)', 'Find keys, protocols, devices that cannot update', 'Share of external services with hybrid key exchange'],
 ['Verify who you hire', 'North Korean IT workers: 122-day median dwell', 'Identity and device checks in hiring and onboarding', 'Anomalies found before access is granted']],
 'An editorial ranking for a typical mid-sized organization, drawn from Parts 1 to 11; a utility, a software vendor or a person at risk of spyware would order it differently.')

table('Settled and open, December 2026', ['Question', 'State of evidence', 'Main sources'], [
 ['Is exploitation the leading way into breaches?', 'Yes, across independent reports', a('DBIR', DBIR) + ', ' + a('M-Trends', MTRENDS) + '; this article\'s KEV analysis'],
 ['Does writing new code in safe languages cut vulnerabilities?', 'Yes, with large measured effects', a('Android', ANDROID_RUST) + '; KEV weakness trend'],
 ['Is ransomware revenue falling?', 'Payment rates yes; total revenue roughly flat', a('Chainalysis', CHAINALYSIS) + ', ' + a('Coveware', COVEWARE_Q3_26)],
 ['Can machines find real vulnerabilities at scale?', 'Yes, verified by reproduction', a('AIxCC', AIXCC) + ', ' + a('Glasswing', GLASSWING_UPD) + ', ' + a('CyberGym', CYBERGYM)],
 ['Do AI agents run intrusions in the wild?', 'Yes, reported by vendor and government; details thin', a('GTG-1002', GTG1002) + ', ' + a('CISA', AOF)],
 ['Do LLM agents triage alerts reliably?', 'No, in current benchmarks', a('ALERT-BENCH', ALERTBENCH) + ', ' + a('interviews', SOC_INTERVIEWS)],
 ['Do benchmarks measure cyber capability accurately?', 'Roughly; audits find 20% task problems', a('Ding and Wu', CYBERGYM_REL)],
 ['Is post-quantum key exchange deployed?', 'On the managed web yes; in mail and self-hosted systems no', a('Wickramasinghe et al.', PQ_GAP) + ', ' + a('Park et al.', PQ_EMAIL)],
 ['Do SBOMs and signatures secure the supply chain?', 'Not yet: data quality and verification lag', a('SBOM study', SBOM) + ', ' + a('Kalu et al.', SIGSTORE2)],
 ['Does hardware memory tagging stop spyware?', 'Unknown: vendor claims, no field data', a('Apple', APPLE_MIE) + ', ' + a('TikTag', TIKTAG)]])

lines('Open problems', [
 ('Unbiased measurement', 'Breach and incident data come from samples chosen by vendors and victims; no public data set measures the rate of compromise in a population.'),
 ('The naming system', 'CVE, NVD enrichment and exploitation evidence cannot keep up with machine-found volume; timelines rest on feeds with known errors (' + a('Bonhomme and Dulaunoy', TIMELINES) + ').'),
 ('Edge-device visibility', 'Appliances that cannot run endpoint sensors, from vendors without mature secure development, remain the main entry point.'),
 ('Verification of machine findings', 'Cheap claims and expensive checks: reproduction requirements, maintainer capacity and triage for volunteer projects.'),
 ('Defensive AI ground truth', 'Detection and response lack verifiable labels, so agents there are trained and evaluated on weak evidence.'),
 ('Agents as identities', 'Credentials, permissions and audit for software that acts for people and reads attacker-controlled text.'),
 ('Legacy code', 'Translating or containing the C and C++ that will not be rewritten; evidence is case studies.'),
 ('Cryptographic long tail', 'Firmware roots, HSMs, cards and industrial links that cannot be updated before quantum or classical breaks matter.'),
 ('Small organizations', 'Utilities, clinics, schools and municipalities with no security staff, which state and criminal actors can reach with the same tools.')])

essay('Assessment', 'ASSESSMENT', [
 "The state of cybersecurity at the end of 2026 is better described as a race between two compounding processes than as winning or losing. On one side, structural defenses are finally showing measured results: memory-safe languages are shrinking a vulnerability class that dominated for decades, phishing-resistant authentication removes the password attack, fewer victims pay ransoms, and post-quantum key exchange reached most of the managed web without anyone noticing. On the other, the attack has moved to where those defenses do not reach: unmanaged edge appliances with shell-injection bugs, tokens and permissions that survive any sign-in method, people persuaded to authenticate for the attacker or paste a command, package registries that run code on install, and self-hosted systems the migrations skip.",
 "Machine-found vulnerabilities accelerate both processes. They let defenders find bugs before release at a scale that was impossible two years ago, and they shrink the time between a bug's existence and its exploitation for everything an agent can reach by scanning. Our reading of CISA's catalog shows the second effect already: more exploited bugs, more of them new, more vendors, and a quarter of new listings exploited by the day they were published. Which effect dominates depends on who ships fixes faster, which favors large vendors with mature pipelines and punishes the long tail of small ones that now supply much of the exploited software.",
 "So the practical conclusion of the year is old advice with new urgency. Know what you expose and expose less; fix what is exploited first; make sign-in phishing-resistant and treat every token and integration as a credential; keep backups that work; write new code safely; and do not let a model's judgment be the last check on anything that matters. None of this is new. What 2026 changed is the time allowed to do it."])

shout('Closing', 'EXPOSE|LESS')

lines('Glossary', [
 ('KEV', "CISA's Known Exploited Vulnerabilities catalog: CVEs with reliable evidence of exploitation in the wild."),
 ('CVE, NVD', 'Common Vulnerabilities and Exposures identifiers, and NIST\'s National Vulnerability Database that enriches them with scores and product data.'),
 ('CVSS, EPSS', 'Severity scoring of a vulnerability\'s properties; and FIRST\'s estimated probability of exploitation in the next 30 days.'),
 ('CWE', 'Common Weakness Enumeration: the class of programming error behind a vulnerability (for example CWE-78, OS command injection).'),
 ('Edge device', 'An internet-facing appliance such as a VPN gateway, firewall, load balancer or file-transfer server.'),
 ('Dwell time', 'Time from an intrusion\'s start to its detection.'),
 ('Initial access broker', 'A criminal who breaks in and sells the access to others, typically ransomware affiliates.'),
 ('AiTM phishing', 'Adversary-in-the-middle: a phishing page that proxies a real sign-in and keeps the session token.'),
 ('Device-code phishing', 'Tricking a user into authorizing the attacker\'s device through the OAuth device authorization flow.'),
 ('ClickFix', 'A lure that persuades users to paste and run a command themselves.'),
 ('Passkey', 'A FIDO2 credential bound to a website\'s origin, resistant to phishing.'),
 ('MTE, MIE, CHERI', 'Arm memory tagging; Apple\'s Memory Integrity Enforcement built on it; capability hardware with bounded pointers.'),
 ('SLSA, Sigstore, SBOM', 'A framework for build provenance; keyless signing with a transparency log; a bill of materials listing software components.'),
 ('Hybrid key exchange', 'A classical and a post-quantum key exchange combined, so both must be broken.'),
 ('Agentic offensive framework', 'CISA\'s term for LLM-driven tools that automate steps of an intrusion.')])

lines('Reading list', [
 ('The year in reports', a('Verizon DBIR 2026', DBIR) + '. ' + a('Mandiant M-Trends 2026', MTRENDS) + '. ' + a('Google 2025 zero-day review', GTIG_0DAY) + '. ' + a('Microsoft MDDR 2026', MDDR) + '. ' + a('ENISA Threat Landscape', ENISA_ETL) + '. ' + a('NCSC Annual Review 2026', NCSC_AR) + '.'),
 ('Vulnerabilities', a('CISA KEV', KEV) + '. ' + a('EPSS', EPSS_PAPER) + '. ' + a('Ties at the Top', TIES) + '. ' + a('Exploited Before It Was Fixed?', TIMELINES) + '. ' + a('Under the Streetlight', STREETLIGHT) + '. ' + a('GCVE', GCVE) + '.'),
 ('Memory safety', a('Rust in Android', ANDROID_RUST) + '. ' + a('Memory Integrity Enforcement', APPLE_MIE) + '. ' + a('TikTag', TIKTAG) + '. ' + a('Biting the CHERI bullet', CHERI_DEF) + '. ' + a('SoK: smart pointers in Rust', SMARTPTR) + '.'),
 ('Crime', a('Showing the Receipts', RECEIPTS) + '. ' + a('Inside LockBit', LOCKBIT) + '. ' + a('LLMs unlock new paths to monetizing exploits', MONETIZE) + '. ' + a('Cyber kittens', KITTENS) + '.'),
 ('Identity and supply chain', a('Salesloft Drift', DRIFT) + '. ' + a('Passkey census', PASSKEY_CENSUS) + '. ' + a('Shai-Hulud', SHAIHULUD) + '. ' + a('npm detectors', NPM_DETECT) + '. ' + a('SBOMs in the wild', SBOM) + '. ' + a('Identity-based signing', SIGSTORE2) + '.'),
 ('States and spyware', a('CERT Polska', CERTPL) + '. ' + a('Volt Typhoon advisory', VOLT_ADV) + '. ' + a('KEV workarounds for OT', OT_KEV) + '. ' + a('Citizen Lab on Paragon', PARAGON_2025) + '.'),
 ('AI', a('SoK: AIxCC', AIXCC_SOK) + '. ' + a('CyberGym', CYBERGYM) + '. ' + a('CyberGym reliability', CYBERGYM_REL) + '. ' + a('Harness study', HARNESS) + '. ' + a('GTG-1002', GTG1002) + '. ' + a('ALERT-BENCH', ALERTBENCH) + '. ' + a('Delegation is the attack surface', DELEGATION) + '.'),
 ('Post-quantum and rules', a('Mind the Gap', PQ_GAP) + '. ' + a('PQC across email', PQ_EMAIL) + '. ' + a('Harvest-now, forge-later', HNFL) + '. ' + a('CRA reporting', CRA_REPORTING) + '. ' + a('Vulnerability coordination under the CRA', CRA_COORD) + '.'),
 ('In bitfilter', a('6.05 predictions for 2027', BF_HN) + '. ' + a('6.10 against AI crawlers and agents', BF_TARPIT) + '. ' + a('6.09 long-running agents', BF_AGENTS) + '. ' + a('2.09 Phrack 73', BF_PHRACK) + '. ' + a('4.01 Rust', BF_RUST) + '. ' + a('6.03 formal methods', BF_FORMAL) + '. ' + a('2.07 MCP security', BF_MCP) + '. ' + a('5.03 hacker zines', BF_ZINES) + '.')])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.11, December 22, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Scope</dt><dd>A state-of-the-field report as of December 22, 2026, with labeled forecasts for 2027. Defender-survey level: attack techniques are described by mechanism and measured effect; no exploit code, payloads, proof-of-concept repositories or intrusion procedures are reproduced or linked.</dd>
    <dt>Sources</dt><dd>Public sources only. The article does not use, cite or claim access to private Discord servers, Telegram channels or other closed communities; Part 11 describes them from published accounts. Papers are reported from their abstracts; most 2025–26 sources are preprints. Vendor and government reports (Verizon, Mandiant and Google, Microsoft, Chainalysis, Coveware, Palo Alto Networks, Anthropic, CISA, ENISA, NCSC, CERT Polska, Citizen Lab) are attributed and some were read through press summaries (The Register, SecurityWeek, BleepingComputer, Dark Reading, The Record, Help Net Security), which are linked where used.</dd>
    <dt>From memory</dt><dd>Some details come from general knowledge rather than a source read for this article: the 70 percent memory-safety share at Microsoft and Chrome; MTE's 16-byte granules and 4-bit tags; npm trusted publishing; NIS2's dates; the SEC rule's four-business-day window; the Pall Mall Process, Lockdown Mode, Advanced Protection and the Apple and Meta lawsuits against spyware vendors; the LockBit takedown in 2024.</dd>
    <dt>Demonstrations</dt><dd>scripts/demo84.py, run {D['run_date']}. CISA KEV catalog version {K['catalog_version']} ({KN:,} entries); CVE publication dates from the CVE Services API (cveawg.mitre.org), one request per CVE, 8 at a time; {K['meta_missing']} without a date. Weakness classes are our grouping of the catalog's CWE fields; edge devices are classified by vendor and product keywords, a heuristic. EPSS scores for {EPN:,} CVEs ({E['model_line'].lstrip('#')}). The EPSS coverage figures are retrospective. Total run time {D['seconds'] / 60:.0f} minutes. Downloads stay in a git-ignored cache. Figures by scripts/art84.py.</dd>
    <dt>Links</dt><dd>arXiv identifiers were checked against the arXiv API; every URL was fetched on December 22, 2026 (scripts/demo84_linkcheck.py). Five pages refuse automated requests (Axios, Dark Reading, SecurityWeek, the SEC) or were unreachable from our network (DARPA); each was confirmed through an Internet Archive snapshot.</dd>
    <dt>Caveats</dt><dd>KEV favors products used by U.S. agencies and depends on what CISA can verify. Attributions of state activity are as published and some are disputed. The forecasts are the editor's estimates.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.11', 'December 22, 2026', TITLE, SUBTITLE, DESC, 'STATE|OF|DEFENSE', 'A field of small bright squares in a grid, most dim and steady; a band along one edge glows brightly and broken, with scattered points burning through the rest.', body)
os.makedirs(f'{ROOT}/issues/6/articles/11', exist_ok=True)
open(f'{ROOT}/issues/6/articles/11/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
