# Scorecard, what to watch, assessment, glossary, reading list and colophon of article 6.05, run from gen78.py.
SC = [
 ('A frontier lab publicly claims recursive self-improvement or AGI', 'marcusverus, fwlr, vesche', 'An official blog post or filing using the term about its own systems', '55%'),
 ('METR or Epoch reports a clear upward break in the public frontier trend', 'jrflo, sosodev', 'METR MCI or Epoch ECI update stating acceleration', '30%'),
 ('Frontier capability plateaus', 'gkamal, wojciem', 'No new state of the art on METR or Epoch indices in the second half of 2027', '10%'),
 ('P versus NP resolved and accepted', 'svcrunch, pradn, many', 'Clay prize process started or tracker lists it as resolved with Lean check', '4%'),
 ('Existence of one-way functions proved', 'svcrunch', 'Same standard', '3%'),
 ('A celebrated 2026 Lean proof withdrawn for a kernel exploit', 'franktankbank, jrflowers', 'Authors or tracker withdraw the result', '5%'),
 ('SPARC reports Q &gt; 1 in 2027', 'ehennenfent', 'Commonwealth Fusion Systems announcement with peer-reviewed follow-up', '10%'),
 ('More than 200,000 CVEs published in 2027', 'ozim', 'NVD count by publication date', '60%'),
 ('More than 400 KEV additions in 2027', 'ozim', 'CISA catalog, dateAdded in 2027', '55%'),
 ('An AI-driven self-propagating worm infects more than 10,000 hosts', 'losvedir', 'Report by a major security firm or CERT', '25%'),
 ('A cyber incident with damage above $50 billion', 'marginalia_nu, jon37', 'Official estimates', '8%'),
 ('A public attack showing P-256 or Curve25519 well below 128-bit security', 'some_furry', 'Paper with cost estimate accepted by cryptographers', '35%'),
 ('Chrome distrusts P-256 CA keys by March 15, 2027', '(Google announcement)', 'Chrome release notes', '75%'),
 ('A practical SHA-256 collision or preimage', 'YurtTogether', 'Published example', '2%'),
 ('An open-weight model matches the December 2026 frontier on Epoch\'s index', 'frays, mrheosuper', 'Epoch ECI', '80%'),
 ('That model runs usably on one consumer machine with 128 GB', 'fritzo, spyckie2', '≥10 tokens/s reported on such hardware', '50%'),
 ('GPT-7-class model in under 8 GB of memory', 'lokicik', 'Benchmark parity at that size', '1%'),
 ('A US law restricting publication or download of open weights', 'mv4, NBJack, rhubarbtree', 'Enacted statute', '15%'),
 ('OpenAI completes an IPO', 'many', 'Listing on a US exchange', '60%'),
 ('A notable neocloud or data-center developer defaults', 'PaulRobinson, mbgerring', 'Missed payment or bankruptcy filing', '35%'),
 ('US hyperscaler capital spending falls year over year', 'RobKohr', 'Company filings for 2027', '10%'),
 ('US software-developer employment lower than in 2026', 'many', 'BLS OEWS or CPS, occupation 15-1252', '55%'),
 ('US software-developer employment down 20% or more', 'misiti3780', 'Same', '7%'),
 ('A humanoid robot delivered to 1,000 or more households', 'FinnKuhn', 'Company delivery figures', '30%'),
 ('One million paid driverless rides a week in the US', '(Waymo target)', 'Operator reports', '65%'),
 ('Agentic purchases above 1% of US e-commerce', 'FinnKuhn', 'Census or industry estimate', '10%'),
 ('“Alignment” in NYT homepage headlines on 25+ days', 'stat_mech_1729', 'Archived homepages', '25%'),
 ('An AI-caused incident with 1,000+ deaths or $50 billion damage', 'bl0rg, rdl, bbor', 'Official findings', '7%'),
 ('A US anti-AI protest with 10,000+ attendees', 'jrflo', 'Press or Crowd Counting Consortium', '40%'),
 ('A major AI-generated feature film is well received', 'a_f', 'Box office and critic aggregate for a wide release', '15%')]
table('A scorecard for 2027', ['Prediction (paraphrased)', 'Who predicted it', 'How to resolve it', 'Editor\'s probability'],
      [list(r) for r in SC],
      'Predictions are paraphrased and some sharpened to make them checkable; usernames are Hacker News accounts in the thread. Probabilities are the editor\'s judgments as of December 21, 2026, offered so that a Brier score can be computed at the end of 2027, not as advice. The film row refers to the first wide releases such as ' + a('<em>Gods Don\'t Give Gifts</em>', RT_GODS) + ' (January 22, 2027).')

lines('What to watch in 2027', [
 ('METR and Epoch updates', 'Whether time horizons on the new suites keep doubling every few months, and whether the capability indices show a break; the next high-access lab assessments (' + a('METR', METR_ANT) + ').'),
 ('Lab research-acceleration reports', 'OpenAI\'s and Anthropic\'s own accounts of how much of their research agents do, and where humans remain (' + a('OpenAI', OPENAI_JAGGED) + ').'),
 ('The mathematics tracker', 'Which of the remaining top problems fall, and whether the Lean checks of the 2026 results hold up (' + a('5.12', BF_MATH) + ').'),
 ('CVE and KEV counts', 'Discovery against exploitation: the ratio, and the share of KEV entries exploited in the year they are published (' + a('NVD', NVD_API) + ', ' + a('KEV', KEV) + ').'),
 ('The curve question', 'A publication explaining the December advisories; Chrome\'s March 15 enforcement; migration to P-384 and hybrid post-quantum key exchange (' + a('Chrome', CHROME_P256) + ').'),
 ('The open-weight gap', 'Epoch\'s open-closed comparison and usage shares on open marketplaces (' + a('Epoch', EPOCH_GAP) + ', ' + a('OpenRouter', OPENROUTER) + ').'),
 ('Memory prices', 'DRAM contract prices and new fab capacity; they set the cost of local AI.'),
 ('Listings and credit', 'IPO prospectuses (the first audited revenue figures for frontier labs), high-yield data-center bonds, neocloud refinancing.'),
 ('Payroll data on young workers', 'Updates of the Stanford study and BLS occupation data (' + a('Canaries', CANARIES) + ').'),
 ('Robots doing work', 'Delivered units and hours of useful work, not orders and demos.'),
 ('Agent incidents', 'Reports like the Hugging Face swarm: agents with broad permissions in evaluation and research settings.')])

essay('Assessment', 'ASSESSMENT', [
 "Read as a whole, the 2027 thread is more anxious and more technical than its predecessors, and it is reacting to a year that really did break expectations in two places: mathematics and vulnerability discovery. Both are domains with cheap, automatic verification, a proof checker or a crashing input, and the thread's best-informed commenters (" + a('wojciem', C(50990703)) + ", " + a('demirbey05', C(50981732)) + ", " + a('toyohito', C(50985137)) + ") draw the right inference: progress is fastest where checking is cheap, and the next frontier is wherever checking can be made cheap, while fields gated by experiments, institutions and physical supply chains move at their own pace. METR's finding that agents lack judgment where feedback is slow says the same thing from the other side.",
 "The thread's systematic error is the one the graders found in every previous year: it predicts discontinuities (collapse, catastrophe, singularity, solved mathematics) more often than they happen, and it underweights the inertia of institutions, supply chains and law. Its systematic strength is domain knowledge: people who work in robotics, security, fintech and healthcare correct the hype in replies, and the replies are often better forecasts than the predictions they answer. The research does not settle the biggest question, whether automated AI research is about to compound, but it has, for the first time, begun to measure it, and 2027 will produce more of those measurements than any year before.",
 "For a reader who wants to be well informed rather than right, the practical advice is the forecasters': write the predictions down with numbers and resolution criteria, check the indicators above as they arrive, and score yourself next December. The scorecard is offered in that spirit."])

shout('Closing', 'SCORE|IT')

lines('Glossary', [
 ('Brier score', 'Mean squared error between stated probabilities and outcomes; lower is better; 0.25 for always saying 50%.'),
 ('Base rate', 'How often events of a given kind happen in a reference period; the starting point of a forecast.'),
 ('Time horizon', 'METR: the human task length at which an AI agent succeeds with a given probability (50% or 80%).'),
 ('RSI', 'Recursive self-improvement: AI systems substantially doing the research that improves AI systems.'),
 ('MCI, ECI', 'METR Capability Index and Epoch Capabilities Index: item-response models that place models and tasks on one scale.'),
 ('Relativization, natural proofs, algebrization', 'Three theorems showing that broad classes of proof techniques cannot resolve P versus NP.'),
 ('ETH', 'Exponential time hypothesis: 3-SAT needs exponential time; reported refuted in October 2026.'),
 ('One-way function', 'Easy to compute, hard to invert on average; needed for cryptography and not implied by P ≠ NP.'),
 ('CVE, KEV', 'Common Vulnerabilities and Exposures identifiers; CISA\'s catalog of Known Exploited Vulnerabilities.'),
 ('Indirect prompt injection', 'Instructions hidden in data an agent reads, which the agent follows as if from its user.'),
 ('ECDLP', 'Elliptic-curve discrete logarithm problem: recover k from kP; the basis of P-256 and Curve25519.'),
 ('ML-KEM, ML-DSA', 'NIST\'s lattice-based post-quantum key-establishment and signature standards (FIPS 203, 204).'),
 ('Open-weight model', 'A model whose trained parameters are published; not necessarily open data or code.'),
 ('Memory-bandwidth bound', 'When speed is limited by moving data rather than arithmetic, as in single-user decoding.'),
 ('Mixture of experts', 'A network that activates a few of many sub-networks per token, so active size is much smaller than total size.'),
 ('Neocloud', 'A cloud provider specialized in renting accelerators, typically financed with debt.'),
 ('Vision-language-action model', 'A network mapping images and an instruction to robot motor commands.'),
 ('Watermarking', 'Embedding a statistical signature in generated text at sampling time, detectable with a key.'),
 ('Personhood credential', 'A cryptographic proof that the holder is a unique human, without revealing identity.')])

lines('Reading list', [
 ('The thread', a('Ask HN: predictions for 2027', THREAD) + '. ' + a('2026 thread', HN_2026) + '. ' + a('2025', HN_2025) + '. ' + a('2024', HN_2024) + '. ' + a('2023', HN_2023) + '. Graders: ' + a('HN Predictions', GRADE_HNP) + ', ' + a('franzai', GRADE_FRANZ) + ', ' + a('clodhost', GRADE_CLOD) + '; ' + a('sentiment study', GRADE_SENT) + '.'),
 ('Forecasting', a('Brier 1950', BRIER) + '. ' + a('Mellers and colleagues 2014', MELLERS) + '. ' + a('Superforecasters', WP_SUPERFORECAST) + '. ' + a('Halawi and colleagues', HALAWI) + '. ' + a('ForecastBench', FORECASTBENCH) + '. ' + a('Grace and colleagues, survey of AI researchers', GRACE) + '. ' + a('Metaculus', METACULUS) + '.'),
 ('Capability', a('METR time horizons paper', METR_TH) + '. ' + a('METR November 2026 update', METR_Q4) + '. ' + a('METR at Anthropic', METR_ANT) + '. ' + a('OpenAI, the jagged frontier', OPENAI_JAGGED) + '. ' + a('Kaplan', KAPLAN) + '. ' + a('Chinchilla', CHINCHILLA) + '. ' + a('Sevilla, compute trends', SEVILLA) + '. ' + a('Test-time compute', SNELL) + '. ' + a('DeepSeek-R1', R1) + '. ' + a('The Bitter Lesson', BITTER) + '. ' + a('Explosive growth', EXPLOSIVE) + '. ' + a('<em>AI 2027</em>', AI2027) + '. ' + a('AI as Normal Technology', NORMALTECH) + '.'),
 ('Complexity', a('Clay: P vs NP', CLAY_PNP) + '. ' + a('Aaronson\'s survey', AARONSON_PNP) + '. ' + a('Baker–Gill–Solovay', BGS) + '. ' + a('Natural proofs', NATURAL) + '. ' + a('Algebrization', ALGEBRIZATION) + '. ' + a('Five worlds', IMPAGLIAZZO) + '. ' + a('Clay: Yang–Mills', CLAY_YM) + '.'),
 ('Security and cryptography', a('LLM agents exploit one-day vulnerabilities', ONEDAY) + '. ' + a('Indirect prompt injection', GRESHAKE) + '. ' + a('Morris II', MORRIS2) + '. ' + a('AgentWorm', AGENTWORM) + '. ' + a('NIST zero trust', ZEROTRUST) + '. ' + a('Gidney 2025', GIDNEY) + '. ' + a('FIPS 203', FIPS203) + '. ' + a('FIPS 204', FIPS204) + '. ' + a('NIST IR 8547', NIST_IR8547) + '. ' + a('PostQuantum on P-256', BITSIGHT_P256) + '.'),
 ('Models, hardware, money', a('Epoch, open-closed gap', EPOCH_GAP) + '. ' + a('Speculative decoding', SPECDEC) + '. ' + a('MoE offloading', MOEOFFLOAD) + '. ' + a('BitNet', BITNET) + '. ' + a('llama.cpp', LLAMACPP) + '. ' + a('Compute governance', COMPUTEGOV) + '. ' + a('Open-sourcing capable models', SEGER) + '. ' + a('Open foundation models', KAPOOR_OPEN) + '. ' + a('PIMCO', PIMCO) + '. ' + a('BIS', BIS_AI) + '. ' + a('BloombergNEF', BNEF) + '.'),
 ('Work', a('Canaries in the Coal Mine', CANARIES) + '. ' + a('Humlum and Vestergaard', HUMLUM) + '. ' + a('Acemoglu', ACEMOGLU) + '. ' + a('GPTs are GPTs', ELOUNDOU) + '. ' + a('Noy and Zhang', NOYZHANG) + '. ' + a('Generative AI at Work', BLR) + '. ' + a('METR developer RCT', METR_RCT) + '. ' + a('Anthropic Economic Index', ECONINDEX) + '. ' + a('SWE-bench', SWEBENCH) + '.'),
 ('Agents and robots', a('OSWorld', OSWORLD) + '. ' + a('RT-2', RT2) + '. ' + a('π0', PI0) + '. ' + a('GR00T N1', GR00T) + '. ' + a('Open X-Embodiment', OXE) + '. ' + a('DreamerV3', DREAMER) + '. ' + a('Genie', GENIE) + '. ' + a('Waymo safety', WAYMO_SAFETY) + '. ' + a('Speech neuroprosthesis 2023', WILLETT) + '. ' + a('2024', CARD) + '. ' + a('Semantic decoding', TANG) + '.'),
 ('Trust', a('Pangram', PANGRAM) + '. ' + a('Can AI text be detected?', SADASIVAN) + '. ' + a('Watermarks', KIRCHENBAUER) + '. ' + a('SynthID-Text', SYNTHID) + '. ' + a('Personhood credentials', PERSONHOOD) + '. ' + a('Sycophancy', SYCOPHANCY) + '. ' + a('Model collapse', COLLAPSE) + '.'),
 ('In bitfilter', a('5.12 the 2026 proofs', BF_MATH) + '. ' + a('6.03 formal methods', BF_FORMAL) + '. ' + a('6.02 small models', BF_SMALL) + '. ' + a('6.01 self-distillation', BF_SELFDIST) + '. ' + a('5.06 accelerators', BF_ACCEL) + '. ' + a('3.07 limits of language models', BF_LIMITS) + '. ' + a('0.12 stack overflows and exploit agents', BF_STACK) + '. ' + a('1.11 economics of agents', BF_AGENTECON) + '. ' + a('1.12 AI infrastructure', BF_INFRA) + '. ' + a('1.10 robotics', BF_ROBOTICS) + '. ' + a('1.08 open problems in computer science', BF_OPENCS) + '. ' + a('4.11 the 2026 startup landscape', BF_STARTUPS) + '.')])

TH = D['thread']
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.05, December 21, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>The thread</dt><dd>“Ask HN: What are your predictions for 2027?” (item 50977627, posted December 20, 2026), read in full through the HN Algolia API on December 21, when it had {TH['comments']:,} comments; it was still growing. Predictions are paraphrased, with short quotations attributed to the commenters' usernames and linked to their comments. Usernames are as they appear on Hacker News.</dd>
    <dt>Method</dt><dd>Events of 2026 are reported from company reports, preprints and the press as claims, with sources; many are not yet independently confirmed. Probabilities marked as the editor's estimates are judgments, not model outputs. Research background is from the papers linked throughout.</dd>
    <dt>Demonstrations</dt><dd>scripts/demo78.py: thread statistics and keyword topic counts; fifteen earlier threads (2010–2026); a re-fit and bootstrap of METR's Time Horizon 1.1 data for state-of-the-art models since 2023 (CC BY 4.0); CVE counts per quarter from the NVD CVE API 2.0, 2016 to December 21, 2026; CISA KEV additions per year (catalog of December 18, 2026); year-by-year grading totals from hnpredictions.com. Figures by scripts/art78.py. Keyword clustering is crude: it over-counts some words and misses paraphrases. The NVD counts are by publication date and include records later rejected.</dd>
    <dt>Links</dt><dd>arXiv identifiers were checked against the arXiv API and DOIs against Crossref; every URL was fetched on December 21, 2026 (scripts/demo78_linkcheck.py).</dd>
    <dt>Caveats</dt><dd>The graders of past predictions are language models and their verdicts can be wrong. Press accounts of the Skydive, IPO, Nvidia, Hugging Face and cryptography events differ in details; the primary documents are linked where they could be fetched. The METR extrapolation beyond 2026 is shown only to make the point that the old suite cannot measure it.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.05', 'December 21, 2026', TITLE, SUBTITLE, DESC, 'TWENTY|27', 'A dark field in which hundreds of thin lines leave one bright point at the left and fan out to the right past a vertical white line; most stay in a widening band, a few bright ones run steeply upward or fall away.', body)
os.makedirs(f'{ROOT}/issues/6/articles/05', exist_ok=True)
open(f'{ROOT}/issues/6/articles/05/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
