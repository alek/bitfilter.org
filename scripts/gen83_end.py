# Practice, assessment, open problems, glossary, reading list and colophon of article 6.10, run from gen83.py.

table('A decision table for site operators', ['Problem', 'First move', 'If that fails', 'Avoid', 'Why'], [
 ['Named AI crawlers you do not want', a('robots.txt', RFC9309) + ' disallow; ' + a('Content Signals', CF_SIGNALS) + ' or ' + a('AI Preferences', AIPREF) + ' line', 'Block by verified identity or published IP ranges', 'Tarpits', 'The named crawlers mostly comply; blocks are cheap and honest'],
 ['Anonymous scrapers overloading a site', 'Caching, static rendering, per-prefix rate limits', a('Proof of work', ANUBIS) + ' or a ' + a('posted password', LWN_ANUBIS_COMMENT) + ' on expensive paths', 'Compression bombs', a('Bombs backfire under swarms', DIALLO2)],
 ['Expensive dynamic pages (git, wikis, search)', 'Move behind a gate that needs reading or a login', 'Serve 410 Gone at old addresses; move the service', 'Endless mazes', 'Mazes cost the server per page'],
 ['Wanting to know who ignores directives', 'Unique trap links and ' + a('labyrinth', CF_LABYRINTH) + '-style decoys', 'Unique ' + a('trap content', TRAPS) + ' for later proof', 'Poison that harms readers', 'Detection and proof last; damage does not'],
 ['Agents acting for users', 'Admit ' + a('signed agents', CF_SIGNED) + '; state a policy in band', 'Rate-limit; require login for actions', 'Distraction, reasoning decoys, injections', 'Costs fall on the user; some are attacks'],
 ['Wanting payment', a('Pay per crawl', CF_PAYPERCRAWL) + ' or licensing', 'Collective licensing; ' + a('terms.txt', TERMSTXT) + '-style terms', 'Paywalls that block archives by accident', 'Identification is the precondition'],
 ['Attacking agents on your own systems', 'Canaries and decoy credentials', a('Context bombs', TRACEBIT_CTX) + ', ' + a('game decoys', TRACEBIT_GAMES) + ' inside your perimeter', 'Active defense against the attacker\'s machine', 'Illegal in most jurisdictions']],
 'An editorial summary of Parts 1 to 10, not a vendor recommendation. \"First move\" favors measures that cost nothing to honest readers.')

table('Settled and open', ['Question', 'State of evidence', 'Main sources'], [
 ['Do AI crawlers impose real costs on small sites?', 'Settled: documented repeatedly', a('Read the Docs', RTD) + ', ' + a('LWN', LWN_2026) + ', ' + a('Wikimedia', WIKIMEDIA)],
 ['Do named crawlers honor robots.txt?', 'Mostly for training crawlers; selectively for fetchers', a('Kim et al.', KIMROBOTS) + ', ' + a('Chen et al.', FETCHREAD)],
 ['Do tarpits stop crawlers?', 'Naive ones; not engineered ones', 'Ars reports; this article\'s model'],
 ['Does tarpit babble damage models?', 'Unmeasured; crude babble is filtered, fluent poison passes', a('Zhang et al.', ANTIAI) + '; this article\'s demonstration'],
 ['Does proof of work stop scrapers?', 'The cheapest ones; bypassed by browser-driving scrapers', a('LWN', LWN_ANUBIS_COMMENT) + ', ' + a('Laurie and Clayton', LAURIE)],
 ['Do CAPTCHAs stop agents?', 'No longer, for current models', a('Plesner et al.', PLESNER) + ', ' + a('Next-Gen CAPTCHAs', NEXTGEN_CAPTCHA)],
 ['Can agents be fingerprinted?', 'Yes, in current studies', a('Fayolle et al.', AGENTFP_FR) + ', ' + a('Kang et al.', AGENTFP_KR)],
 ['Do page injections steer agents?', 'Often in benchmarks; rarely in the wild today', a('Khodayari et al.', IPI_WILD) + ', ' + a('WASP', WASP)],
 ['Does deception slow attacking agents?', 'Yes, moderately, until they learn to expect it', a('Tracebit', TRACEBIT_GAMES) + ', ' + a('Rouxii', ROUXII)],
 ['Is defensive time-wasting lawful?', 'Blocking and slowing yes; harming the visitor unclear to unlawful', a('Van Buren', VANBUREN) + ', ' + a('EU DSM Art. 4', DSM)]])

essay('Assessment', 'ASSESSMENT', [
 "The techniques for wasting machines' time are old, and their history predicts their present. Tarpits, spider traps and poisoned pages worked against the first generation of spam harvesters and failed against the second, which learned timeouts, budgets and duplicate detection; the measurements and the model in this article say the same of AI crawlers. Hastily written scrapers fall into mazes and slow drips; crawlers engineered like search engines barely notice. Proof of work and CAPTCHAs price out the cheapest scrapers and are being priced in by the rest. Poisoning works when targeted and written fluently, and crude babble is filtered, though by heuristics a period can defeat.",
 "Against agents the picture is newer and moving faster. Undefended agents are distractible, persuadable and loop-prone, and a page can waste their time or steer them; the deception experiments against attacking agents, including the chess game with a two-minute delay on every move, are the clearest measurements of how much. But the costs of distracting an agent fall mostly on its user, the techniques overlap with fraud, and the agent architectures arriving in 2026 separate instructions from content by design, which will make page text inert. What lasts, in every era, is detection and proof: the canary that fires whatever the visitor does, the unique trap that shows who trained on what, the fingerprint that tells an agent from a person.",
 "The durable answers are therefore the unglamorous ones: sites that are cheap to read, preferences that say what for, identification that lets cooperative machines in and pays for what they take, and gates that require attention or identity rather than ingenuity. The tarpit remains what Wellons said it was, a device that should cost the attacker more than the defender; against today's adversaries that condition holds only at the margins, and the margins are where the volunteers who run the open web's infrastructure live. That is reason enough to understand the tools, and reason enough to use the gentlest one that works."])

lines('Open problems', [
 ('Independent measurement', 'Public, vendor-neutral data on crawler volume, compliance and evasion; most numbers now come from content-delivery networks that sell the remedy.'),
 ('Purpose-binding', 'A way for a site to admit a page for search and answers while denying it for training, enforceable rather than requested.'),
 ('Tarpit effectiveness', 'Field measurements of how much crawl effort tarpits actually consume across operators, not anecdotes from logs.'),
 ('What poison survives', 'Whether tarpit and poison output that passes curation measurably changes trained models, at realistic proportions.'),
 ('Agent identity without surveillance', 'Distinguishing agents, scripts and people without fingerprinting every visitor.'),
 ('Exchange rates', 'A shared metric for defender cost against adversary cost, in the spirit of the deception exchange rate, for web defenses.'),
 ('Collateral accounting', 'Measures of what defenses cost archives, accessibility tools and users of agents, so that trade-offs are argued from data.'),
 ('Law', 'Whether serving harmful content to an unwanted client, or injecting instructions into its context, is lawful; no case law yet.')])

shout('Closing', 'CHEAP|TO|READ')

lines('Glossary', [
 ('Tarpit', 'A service that deliberately delays or prolongs interactions with unwanted clients; from LaBrea and the teergrube.'),
 ('Labyrinth, maze', 'An endless set of generated pages linked so that a crawler following links never exits.'),
 ('Slow drip', 'A response sent in small pieces over a long time to hold a client\'s connection.'),
 ('Markov babble', 'Text generated by a word-level Markov chain: locally plausible, globally meaningless.'),
 ('Crawl-to-refer ratio', 'Pages a platform fetches per visitor it sends back to the site.'),
 ('Proof of work', 'A puzzle a client must solve, costly to solve and cheap to verify, before it is served.'),
 ('Web Bot Auth', 'IETF work on signing automated requests with HTTP Message Signatures so sites can verify the bot.'),
 ('Residential proxy', 'A service routing requests through consumer devices, often without their owners\' informed consent.'),
 ('JA4', 'A family of network fingerprints of TLS, HTTP and TCP clients.'),
 ('Indirect prompt injection', 'Instructions placed in content a model will read, aimed at the model rather than the person.'),
 ('Reasoning slowdown', 'Inputs that make a reasoning model generate many more reasoning tokens without changing its answer.'),
 ('Canary', 'A decoy resource whose use or access raises an alert.'),
 ('Context bomb', 'Tracebit\'s term for a canary whose content trips an attacking model\'s safety refusals.'),
 ('Copyright trap', 'A unique fictitious passage inserted into a work so that training on it can be detected later.')])

lines('Reading list', [
 ('Costs and traffic', a('Cloudflare 2026 Year in Review', CF_YIR2026) + '. ' + a('LWN, An update on the scraper situation', LWN_2026) + '. ' + a('Wikimedia on crawlers', WIKIMEDIA) + '. ' + a('d\'Hondt and Walsh', DHONDT_NEW) + '. ' + a('Chen, Qazi and Canini', FETCHREAD) + '.'),
 ('Saying no', a('RFC 9309', RFC9309) + '. ' + a('Consent in Crisis', CONSENT) + '. ' + a('Bouchaud and Ramaciotti', BOUCHAUD) + '. ' + a('IETF AI Preferences', AIPREF) + '. ' + a('Web Bot Auth', WBA_DRAFT) + '. ' + a('terms.txt', TERMSTXT) + '.'),
 ('Lineage', a('Endlessh', ENDLESSH) + '. ' + a('Mercator', MERCATOR) + '. ' + a('IRLbot', IRLBOT) + '. ' + a('Cloak of Visibility', CLOAK) + '. ' + a('Proof-of-work proves not to work', LAURIE) + '.'),
 ('Tarpits and gates', a('Ars Technica on tarpits', ARS_TARPIT) + '. ' + a('AI Labyrinth', CF_LABYRINTH) + '. ' + a('Anubis', ANUBIS) + '. ' + a('Breaking reCAPTCHAv2', PLESNER) + '. ' + a('Next-Gen CAPTCHAs', NEXTGEN_CAPTCHA) + '.'),
 ('Identification', a('JA4+', JA4) + '. ' + a('Resident Evil', RESIDENT_EVIL) + '. ' + a('Fayolle et al.', AGENTFP_FR) + '. ' + a('Kang et al.', AGENTFP_KR) + '. ' + a('Shy Guys', SHYGUYS) + '.'),
 ('Poisoning and filtering', a('Carlini et al.', CARLINI) + '. ' + a('Souly et al.', SOULY) + '. ' + a('Hönig et al.', MIMICRY) + '. ' + a('Anti-AI in the Wild', ANTIAI) + '. ' + a('FineWeb', FINEWEB) + '. ' + a('Copyright traps', TRAPS) + '.'),
 ('Agents', a('Greshake et al.', GRESHAKE) + '. ' + a('Khodayari et al.', IPI_WILD) + '. ' + a('Pop-ups', POPUPS) + '. ' + a('OverThink', OVERTHINK) + '. ' + a('CaMeL', CAMEL) + '. ' + a('Recuse Signal', RECUSE) + '.'),
 ('Deception', a('LLM Agent Honeypot', LLMHONEYPOT) + '. ' + a('Mantis', MANTIS) + '. ' + a('Tracebit, context bombs', TRACEBIT_CTX) + '. ' + a('Tracebit, agents play games', TRACEBIT_GAMES) + '. ' + a('Gingerbread House', GINGERBREAD) + '. ' + a('Rouxii', ROUXII) + '.'),
 ('In bitfilter', a('5.01 obfuscation and adversarial resistance to AI', BF_OBFUSC) + '. ' + a('5.03 hacker zines', BF_ZINES) + '. ' + a('2.07 MCP server engineering', BF_MCP) + '. ' + a('5.05 site reliability engineering', BF_SRE) + '. ' + a('6.05 predictions for 2027', BF_HN) + '. ' + a('1.11 the economics of AI agents', BF_AGENTECON) + '. ' + a('3.05 normalizing data', BF_NORMALIZE) + '.')])

RB = D['robots']; TS = D['tarpit']['setup']
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.10, December 21, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Method</dt><dd>Papers are reported from their abstracts and, where noted, their main text; most 2025–26 sources are preprints. Company research (Cloudflare, Tracebit, Palo Alto Networks, Google) is reported as published and attributed. Press reports (Ars Technica, The Register, LWN, TechCrunch, MIT Technology Review) are attributed to the outlets. Attack techniques are described at the level of mechanism and measured effect; no payloads are reproduced.</dd>
    <dt>From memory</dt><dd>A few details come from general knowledge or the papers' main text rather than abstracts or fetched pages: IRLbot's 6.3 billion pages and its budget design; Manku and colleagues' 64-bit SimHash over eight billion pages; Cloak of Visibility's 95.5 percent accuracy; JA3's 2017 Salesforce origin; Project Honey Pot's 2004 start; Resident Evil's finding about unwitting exit nodes; Carlini and colleagues' use of expired domains; LaBrea's figures as quoted in 2001 coverage; the Van Buren \"gates-up-or-down\" reading.</dd>
    <dt>Demonstrations</dt><dd>scripts/demo83.py. robots.txt survey: the top 1,000 domains of Tranco list {RB['tranco_list']} (December 20, 2026), one fetch of /robots.txt each (falling back to www.), a User-Agent naming the survey, 8 parallel requests, 10 s timeout; {RB['fetched_ok']} files with user-agent groups; root access evaluated with Python's urllib.robotparser. Babble test: {D['babble']['n_real']} pages of {D['babble']['words']} words from {', '.join(D['babble']['real_books'])}; {D['babble']['n_each']} pages each of word-level Markov chains (order 1 to 3) trained on {', '.join(D['babble']['source_books'])} and of continuations sampled from SmolLM2-135M; Project Gutenberg texts; GPT-2 (124M) perplexity on the first 512 tokens; Gopher-style rules as published; 8-word shingles. Crawler model: discrete-event, {TS['slots']} connections, {TS['hosts']:,} hosts, one simulated hour. Total run time {D['seconds'] / 60:.0f} minutes on a laptop. Figures by scripts/art83.py.</dd>
    <dt>Links</dt><dd>arXiv identifiers were checked against the arXiv API and DOIs against Crossref; every URL was fetched on December 21, 2026 (scripts/demo83_linkcheck.py). Iocaine's home page serves generated text to scripted clients, as the article describes, so its documentation is linked instead.</dd>
    <dt>Caveats</dt><dd>Model names in Tracebit's experiments are as Tracebit gives them. The crawler model and the babble test illustrate mechanisms; their numbers depend on stated assumptions. The robots.txt survey checks the site root only and understates path-level restrictions.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.10', 'December 21, 2026', TITLE, SUBTITLE, DESC, 'TARPIT|AND|MAZE', 'A dark field crossed by a dense branching maze of thin bright paths that turn back on themselves; a single bright trail enters from the left edge and loses itself in the turns.', body)
os.makedirs(f'{ROOT}/issues/6/articles/10', exist_ok=True)
open(f'{ROOT}/issues/6/articles/10/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
