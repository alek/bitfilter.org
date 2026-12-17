# Part 13 (assessment), glossary, reading list and colophon of article 5.05, run from gen65.py via exec().
opener(13, 'Assessment', 'STATE', 'What is settled, what is argued, what is open.')
table('Settled and open', ['Question', 'State', 'Main sources'], [
 ['Do changes cause most outages?', 'Settled across every study and report', a('Gunawi 2016', COS) + ', ' + a('Liu 2019', AZURE_BUGS) + ', part 1'],
 ['Is recovery code the weak point?', 'Settled; simple tests of error handling catch much of it', a('Yuan 2014', SIMPLE)],
 ['Are metastable failures common in severe outages?', 'Established; prevention is open', a('Huang 2022', META_WILD) + ', ' + a('HotOS 2025', META_ANALYZE)],
 ['Should retries be budgeted?', 'Settled in principle; often not done', a('SRE book', SRE_OVERLOAD) + ', ' + a('Builders\' Library', BL_RETRY)],
 ['How should data and configuration be rolled out?', 'Converging on staged, flagged, validated rollout; many pipelines still global', a('Google 2025', GCP_2025) + ', ' + a('Cloudflare 2025', CF_2025)],
 ['How to detect gray and fail-slow failure?', 'Open; observer-based and validation approaches work in pieces', a('Panorama', PANORAMA) + ', ' + a('SuperBench', SUPERBENCH)],
 ['Can GPU clusters reach CPU-cluster reliability?', 'Open; 90%+ ETTR is reported at scale with heavy engineering', a('ByteRobust', BYTEROBUST) + ', ' + a('Meta', META_RSC)],
 ['Can AI agents diagnose incidents?', 'Narrow tasks yes; open-ended diagnosis poorly so far', a('ITBench', ITBENCH) + ', ' + a('RCACopilot', RCACOPILOT)],
 ['Is deterministic simulation practical beyond databases?', 'Growing; needs determinism designed in', a('FoundationDB', FDB) + ', ' + a('TigerBeetle', TIGERBEETLE)],
 ['Are MTTR and incident counts useful?', 'Largely discredited as targets', a('VOID', VOID)],
 ['Can static stability be verified across a dependency graph?', 'Open; no one has the whole graph', a('AWS 2025', AWS_2025) + ', ' + a('Builders\' Library', BL_STATIC)]])
essay('Open problems', 'OPEN', [
 "The dependency graph. Every large 2025 outage crossed a dependency its operators had not treated as critical, and no published system keeps an accurate, queryable, global graph of runtime dependencies at hyperscale, let alone checks it for cycles through control planes. Tracing gives pieces; the whole is reconstructed after incidents. Making the graph a maintained artifact, checked like code, is probably the largest open problem in the field.",
 "Predicting metastability. The theory explains metastable failures after the fact; tools that find a system's vulnerable states before production, by load-testing recovery paths or by modeling amplification, are at the research stage. Related is the problem of recovery itself: how to bring a large system back up without a thundering herd, which every 2025 report addresses by hand.",
 "Gray failure in hardware at AI scale. GPU fleets combine young hardware, synchronous workloads and redundancy that hides degradation, the worst case for gray failure. Validation, straggler detection and silent-error screening work, but they are expensive, and the field lacks shared data: each operator publishes its own definitions and numbers. And automation in the incident loop: language-model agents will be given more authority, and the field has almost no evidence on how that changes the humans' ability to handle the incidents the agents cannot."])
essay('Assessment', 'ASSESSMENT', [
 "Site reliability engineering in 2026 knows a great deal. The research of the last fifteen years, largely produced with the hyperscalers, has named the failure modes that matter (gray, fail-slow, partial, metastable, silent), measured where incidents come from (changes, recovery code, hidden dependencies), and produced techniques that work when applied: budgeted retries and deadline propagation, admission control, cells and shuffle sharding, static stability, staged and attributed rollouts, intent-based enforcement, deterministic simulation and principled fault injection. The simulations in this article show how much of the difference is in a few design choices.",
 "What it knows does not reliably reach production, even at the companies that wrote the papers. The outages of 2024 and 2025 were caused by data pushed globally without staging, code paths without flags or error handling, retries without randomized backoff, and dependencies that crossed the line between data and control planes, all failure modes named and documented years earlier. That is the resilience engineers' point: knowledge does not prevent drift toward the boundary, and organizations keep systems up by continuous adaptation, not by having read the literature.",
 "The new frontier, GPU clusters and the neoclouds that run them, is repeating the field's history at speed: first loud failures and checkpoint economics, then gray and slow failures, now validation, fleet statistics and automated diagnosis. Its distinctive problem is synchrony, which turns every slow part into a slow whole. Its opportunity is that it can adopt, from the start, the lessons that web-scale operators learned through outages."])
shout('Closing', 'STAY|UP')
lines('Glossary', [
 ('SLI, SLO', 'Service-level indicator (a measured quantity) and objective (a target for it over a window).'),
 ('Error budget', 'The allowed unreliability, 1 − SLO, spent on change and risk.'),
 ('Burn rate', 'How fast the error budget is being consumed relative to an even spend.'),
 ('Gray failure', 'A failure seen by some observers (clients) and not others (the failure detector).'),
 ('Fail-slow', 'A component that keeps working at a fraction of its normal speed.'),
 ('Limplock', 'A scale-out system slowed to the speed of its one degraded component.'),
 ('Metastable failure', 'A failure state sustained by the system\'s own feedback after its trigger is gone.'),
 ('Hedged request', 'A second copy of a request sent after a delay; the first answer wins.'),
 ('Admission control', 'Rejecting work at entry so that admitted work completes in time.'),
 ('Deadline propagation', 'Passing the caller\'s deadline down so that each layer can drop expired work.'),
 ('Cell', 'An independent, complete copy of a service serving a fixed subset of customers.'),
 ('Shuffle sharding', 'Assigning each customer a random combination of workers to limit shared fate.'),
 ('Static stability', 'Continuing in the last known good state when a control plane or dependency fails.'),
 ('ETTR', 'Effective training time ratio: the share of wall-clock time a training job makes progress.'),
 ('Deterministic simulation', 'Running a distributed system in one process with all nondeterminism controlled by a seed.'),
 ('Dark debt', 'STELLA: latent, unseen interactions in a complex system that surface as anomalies.')])
lines('Reading list', [
 ('Books and guides', a('Site Reliability Engineering', SRE_BOOK) + '. ' + a('The Site Reliability Workbook', SRE_WB) + '. ' + a('Building Secure and Reliable Systems', SRE_SECURE) + '. ' + a("Amazon Builders' Library", BL) + '.'),
 ('Failure studies', a('Why Does the Cloud Stop Computing?', COS) + '. ' + a('Simple Testing', SIMPLE) + '. ' + a('Gray Failure', GRAY) + '. ' + a('Fail-Slow at Scale', FAILSLOW) + '. ' + a('Partial failures', PARTIAL) + '. ' + a('Metastable failures', META_HOTOS) + '. ' + a('in the wild', META_WILD) + '. ' + a('Cores that don\'t count', CORES) + '.'),
 ('Overload and the tail', a('The Tail at Scale', TAIL) + '. ' + a('Breakwater', BREAKWATER) + '. ' + a('DAGOR', DAGOR) + '. ' + a('Prequal', PREQUAL) + '. ' + a('Defcon', DEFCON) + '. ' + a('Retries and jitter', BL_RETRY) + '.'),
 ('Containment and change', a('Shuffle sharding', BL_SHUFFLE) + '. ' + a('Static stability', BL_STATIC) + '. ' + a('Physalia', PHYSALIA) + '. ' + a('Holistic configuration', HOLISTIC) + '. ' + a('Gandalf', GANDALF) + '. ' + a('Conveyor', CONVEYOR) + '. ' + a('Prodspec and Annealing', PRODSPEC) + '.'),
 ('Fleets and GPUs', a('Borg', BORG) + '. ' + a('Twine', TWINE) + '. ' + a('Narya', NARYA) + '. ' + a('Evolve or Die', EVOLVE) + '. ' + a('Revisiting reliability', META_RSC) + '. ' + a('SuperBench', SUPERBENCH) + '. ' + a('ByteRobust', BYTEROBUST) + '. ' + a('Delta', DELTA) + '.'),
 ('Observability and AIOps', a('Monarch', MONARCH) + '. ' + a('Dapper', DAPPER) + '. ' + a('Hindsight', HINDSIGHT) + '. ' + a('RCACopilot', RCACOPILOT) + '. ' + a('ITBench', ITBENCH) + '. ' + a('Ironies of Automation', BAINBRIDGE) + '.'),
 ('Testing and people', a('FoundationDB', FDB) + '. ' + a('Lineage-driven fault injection', LDFI) + '. ' + a('Filibuster', FILIBUSTER) + '. ' + a('Systems correctness at AWS', AWS_CORRECT) + '. ' + a('How Complex Systems Fail', COOK) + '. ' + a('STELLA', STELLA) + '. ' + a('Four concepts for resilience', WOODS) + '.'),
 ('In bitfilter', a('1.12 AI infrastructure', BF_INFRA) + '. ' + a('2.10 RDMA and kernel bypass', BF_RDMA) + '. ' + a('3.06 Containers and microVMs', BF_CONT) + '. ' + a('3.08 Storage engines', BF_STORAGE) + '. ' + a('3.12 TLA+ and seL4', BF_TLA) + '. ' + a('2.07 MCP servers', BF_MCP) + '.')])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.05, December 17, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, public incident reports and practitioner essays linked throughout, with DOIs checked against Crossref, arXiv identifiers against the arXiv API and other addresses for a live page on December 17, 2026. Numbers attributed to companies (precision and recall, reductions in interruptions, effective training time, deployment statistics) are the companies' own published figures and have not been independently reproduced; incident timelines and causes are as stated in each company's report. Vendor products are deliberately not reviewed; open-source projects appear where they embody an idea, and one commercial company (Antithesis) is mentioned for its approach. The three simulations (scripts/demo65.py, figures scripts/art65.py) are toy models chosen to show mechanisms, not to predict any real system; they run in seconds.</dd>
    <dt>Left out</dt><dd>The SEC order on Knight Capital and Jim Gray's Tandem report are linked through Internet Archive copies because the original hosts refuse automated requests. OpenRCA's exact success rates are not quoted because its paper page could not be read automatically; its repository is linked instead. The VOID's report pages render only in a browser, so its findings are summarized without specific figures. Security incidents and attacks are out of scope.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.05', 'December 17, 2026', TITLE, SUBTITLE, DESC, 'SITE|RELIABILITY', 'A fleet of machines as a grid of small gray squares, a few dark or dimmed, one rectangular cell drained to black.', body)
os.makedirs(f'{ROOT}/issues/5/articles/05', exist_ok=True)
open(f'{ROOT}/issues/5/articles/05/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
