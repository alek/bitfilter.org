# Part 10 (consequences), glossary, reading list and colophon of article 5.12.
T = D['tracker']
_byname = {p['name']: p for p in _T.values()}
opener(10, 'Consequences', 'WHAT|NOW', 'Kinds of machine involvement, credit, reactions, and what is left.')

essay('Kinds of machine involvement', 'KINDS', [
 "'Solved by AI' covers very different things. At one end are search tools: FunSearch (" + a('Nature, 2023', FUNSEARCH) + ") and AlphaEvolve (" + a('2025', ALPHAEVOLVE) + ") evolve programs that construct objects, such as cap sets or packings, and have improved bounds without proving theorems; article " + a('0.08', BF_CIRCLE) + " describes such work on circle packing. Suvrit Sra's report of more than fifteen counterexamples found with GPT over a year (" + a('arXiv', SRA) + "; " + a('library', SRA_REPO) + ") is in the same spirit: the model proposes, the human checks. Then come formal provers, trained to write Lean, which won competition medals in 2024 and 2025 (" + a('1.01', BF_LEAN) + ").",
 "The 2026 results are mostly of a third kind: general reasoning models writing research manuscripts, sometimes in swarms of hundreds or thousands of agents that check each other, with Lean formalizations produced afterward, often by another model. The amount of human steering varies, and the tracker's labels follow the authors. Alpöge's work with Claude is described as collaborative; OpenAI's repository as an evaluation in which the model was posed about 4,000 problems; Epoch's Köthe run as autonomous within a harness; the resolution of singularities as anonymous.",
 "These distinctions matter for credit and for what one learns. A counterexample found by search can be checked by anyone and needs no understanding of how it was found. A long proof found by a reasoning model and verified only by a kernel is certain, if the statement is right, but may teach no one anything until a human explains it. A survey by " + a('Jiang and others', JIANG_SURVEY) + " and notes by " + a('Shurui Liu', LIU_NOTES) + " map these modes in more detail."])

essay('Withdrawals, repairs and disputes', 'ERRATA', [
 "Not everything has held. On October 7 OpenAI withdrew three manuscripts on the Hodge conjecture, for split abelian eightfolds, Kuga–Satake correspondences and products of K3 surfaces, after a sign error invalidated a cancellation argument, and revised fourteen others with proof repairs and corrected statements (" + a('history', OAI_HIST) + "). None of the forty-one depends on the withdrawn papers, but the episode shows what the readme means by 'raw research data'.",
 "The disputes on the list are of two kinds. One is fidelity: whether a Lean statement or development matches the written result, as argued for Navier–Stokes (" + a('Bastounis, Circelli and Hansen', NS_LOST) + "). The other is scope: whether what was proved is the conjecture or a nearby statement, as for Zauner (" + a('Khodaiemehr', KHODA) + "), the matrix multiplication exponent (division-free circuits) and restriction (interior range). Neither kind is about whether the kernel made a mistake.",
 "Expect more of both. Ten of the forty-one have no formal proof, and the manuscripts behind them run to tens or hundreds of pages each; the history of mathematics suggests that some fraction of long, unrefereed proofs contain gaps, whoever writes them."])

essay('Credit and authorship', 'CREDIT', [
 "Several results now have two claimants. Alpöge announced on December 7 that he and a colleague had used Claude on abc, Vojta, Zilber–Pink and related problems, sharing Lean statements; OpenAI released its own proofs on December 12, with a note acknowledging the announcement (" + a('history', OAI_HIST) + "). The Riemann hypothesis has two proofs, three weeks apart, by different routes. The ETH refutation has OpenAI and Anthropic formalizations a day apart. The tracker draws such squares split on the diagonal.",
 "Most manuscripts in OpenAI's repository have no human author, and the company says it defers to the community on credit and precedence. Anthropic's papers are credited to 'Claude (Anthropic)'. The resolution of singularities has no author at all. Terence Tao has written about who owns an AI-derived profile of a mathematician's work (" + a('blog', TAO_EMBED) + ") and introduced a venue, anonymath.ai, that verifies anonymous submissions with a model before publication (" + a('blog', TAO_ANON) + ").",
 "Journals have no settled policy for papers whose main author is a model, and prizes are worse placed. The Clay Institute's rules require publication in a refereed venue and two years of acceptance; whether a Lean-certified proof with a four-page note qualifies is a question the institute has not answered in public."])

essay('What mathematicians have said', 'REACTIONS', [
 "Terence Tao's blog has been the main public forum. In September he hosted a series of posts on 'proofs and prompts' (" + a('one of them', TAO_PPP) + "), and one guest post's title states a widely shared worry: that deep theorems were scarce and difficult and so served to identify deep thought, and AI has broken this system (" + a('post', TAO_DEEP) + "). A November post discusses a physicist's version of the same questions (" + a('post', TAO_PHYS) + ").",
 "On the Riemann hypothesis, " + a('Nature', NATURE_RH) + " reported both astonishment and complaints that the four-page note was too thin; the " + a('Science Media Centre', SMC_RH) + " gathered experts who stressed that a check of the definitions is the remaining human task. Hiroki " + a('Fukui', FUKUI) + " argues, in a history of how proofs have been accepted since 1665, that November 2026 marks a turning point: once a statement is fixed, the kernel's check no longer needs peer review, and what remains for referees is the statement and the significance.",
 "Others emphasize continuity. " + a('Askianakis', ASKIANAKIS) + " finds the Riemann proof made almost entirely of documented techniques. Ryan " + a('Alweiss', ALWEISS) + " proposes to measure the 'AI-difficulty' of conjectures and asks which problems need a stronger model and which only more compute, a question that gives human expertise a new role. The many expositions written within weeks, of the Köthe, Jacobian and Riemann proofs, show mathematicians doing what they have always done with a new proof: making it understood."])

essay('What it means for evaluating AI', 'EVALUATION', [
 "Benchmarks for AI mathematics went from contest problems to research in three years. " + a('miniF2F', MINIF2F) + " (2021) and " + a('PutnamBench', PUTNAMBENCH) + " (2024) were saturated by 2026 (" + a('1.01', BF_LEAN) + "); " + a('FrontierMath', FRONTIERMATH) + " (2024), with research-level problems written for the purpose, followed. OpenAI's readme says the company expanded its evaluations to open problems because its existing mathematical evaluations had saturated.",
 "Open problems have properties that make them unusually good evaluations: they are not in any training set as solved, their difficulty is certified by decades of failure, and their solutions can be checked, by kernel or by experts. They are also unusually bad: there are few of them, they cannot be rerun, and a solved one is gone. The tracker's hundred is now partly used up.",
 "For the study of AI generally, the list is evidence of a capability that is hard to dismiss as memorization: dozens of results that nobody had. What it does not show is how often the models fail, since failures are not published, or what each success cost; the repository's figure of about three hours of reasoning per result, out of about 4,000 problems posed, is the only public number. Articles " + a('3.07', BF_LIMITS) + " and " + a('5.06', BF_ACCEL) + " discuss the theoretical and hardware sides of what such runs require."])

essay('What it means for mathematics', 'PRACTICE', [
 "Three things change if the list holds. The first is the role of the referee, which shifts from checking proofs to checking statements and judging significance, and to explaining: a proof no human understands is a fact without an explanation, and mathematicians value the explanation. The expositions of 2026 are a new genre, papers that make a machine's proof legible, and they may become one of the main things mathematicians write.",
 "The second is the economy of problems. Famous conjectures organized careers and fields; many papers proved results 'assuming the Riemann hypothesis' or 'assuming abc'. Those hypotheses are now claimed theorems, and fields built around open problems, like fine-grained complexity around SETH or homological algebra around its conjectures, have to find new organizing questions. Counterexamples hit hardest: Hadwiger, Jacobian and Baum–Connes were widely believed to be true.",
 "The third is formalization. The results that have been absorbed fastest are the ones with both a Lean proof and a short human idea. The pressure now runs toward formalizing the statements of all major conjectures, so that a claimed proof can be checked on arrival, which Alpöge's group did by publishing Lean statements before proofs. Article " + a('5.09', BF_POSTMETA) + " discusses, from the philosophical side, what it means for meaning to be fixed by formal statements."])

table('Still open: the top of the list', ['Rank', 'Problem', 'Field', 'Posed'], [
 [str(_byname[n]['rank']), n, _byname[n]['field'], str(_byname[n]['posed'])] for n in T['top10_open']],
 'The twelve highest-ranked of the fifty-nine problems the tracker lists as unsolved on December 17, 2026. P versus NP, Birch and Swinnerton-Dyer and Hodge are Clay Millennium problems; Goldbach dates to 1742. Some, like the Ramanujan–Petersson conjecture, are partly proved, which the ranking does not record.')

essay('Open questions', 'OPEN', [
 "<b>Which claims will survive?</b> The ten with written proofs only, and the youngest, from the December 11 and 12 releases, are the ones to watch. <b>Are the statements right?</b> For the formal results, a community audit of challenge files against standard formulations, especially for Zauner, restriction and the matrix multiplication exponent, is the remaining check. <b>What do the proofs teach?</b> A proof of the Riemann hypothesis that recombines known tools tells us those tools were stronger than we thought; whether it opens new directions is a question for the next decade.",
 "<b>Why now, and why these?</b> The tracker's month-by-month record shows almost nothing before July and twenty-one problems in October, mostly from one release. Whether that reflects a jump in capability, a decision to publish, or both, is not public. <b>What about the remaining fifty-nine?</b> P versus NP, Birch and Swinnerton-Dyer, Hodge, Goldbach and cosmic censorship are still open on the list, and the absence of claims about them is itself informative. <b>Who writes mathematics next year?</b> Tao's venue for anonymous verified submissions and Anthropic's and OpenAI's public repositories suggest the formats are changing faster than the institutions."])

essay('Assessment', 'ASSESSMENT', [
 "By the tracker's count, forty-one of the hundred most-studied open problems in mathematics have resolutions released in 2026, and thirty-one of them have a Lean proof. Even with heavy discounting, for wrong statements, narrow scopes, and written proofs that will develop gaps, this is the largest change in what is known in mathematics in any single year we know of. The Jacobian conjecture, Köthe, the cycle double cover and the invariant subspace problem already look settled by every standard; the Riemann hypothesis, on the strength of a certified formal proof and two independent proofs, very likely is; the rest are in between.",
 "For a non-specialist, the practical lesson is to read the status of each claim rather than the headline. 'Proved' on the tracker means a proof was released. 'Lean-checked' means a kernel accepted a proof of a formal statement, which is strong evidence that the statement is true and no evidence that it is the conjecture. 'Expository paper by outside mathematicians' means the result is entering mathematics as a shared understanding.",
 "For mathematics, the year moved the hard part of the work. Finding proofs of famous conjectures, the activity that defined the field's heroes, has become something machines can do, at least sometimes. Stating problems precisely, judging which results matter, and explaining why they are true have become, more than before, the human share."])

shout('Closing', 'QED|FOR NOW')

lines('Glossary', [
 ('Conjecture', 'A statement believed true but not proved. A counterexample disproves it.'),
 ('Lean', 'A proof assistant: a programming language whose kernel checks every step of a formal proof.'),
 ('Mathlib', 'Lean\'s shared library of formalized mathematics, well over a million lines.'),
 ('Challenge file', 'A short Lean file stating a theorem with Mathlib\'s definitions only, checked separately from the proof.'),
 ('Comparator', 'A tool that checks a solution proves exactly the challenge\'s statements with permitted axioms.'),
 ('Kernel', 'The small trusted part of a proof assistant that checks proofs.'),
 ('Zeta function', 'ζ(s) = 1 + 2⁻ˢ + 3⁻ˢ + …, extended to complex s; its zeros encode the primes.'),
 ('L-function', 'A generalization of zeta attached to an arithmetic object, such as a character or a representation.'),
 ('Radical', 'The product of the distinct primes dividing a number; rad(72) = 6.'),
 ('Effective', 'Giving a bound that can in principle be computed, not merely proving one exists.'),
 ('Hausdorff dimension', 'A notion of dimension that can be fractional, used for very irregular sets.'),
 ('Blow-up', 'A solution of an equation becoming infinite in finite time.'),
 ('Counterexample', 'An explicit object showing a statement false.'),
 ('Fine-grained complexity', 'The study of exact running-time exponents, often conditional on ETH or SETH.')])

lines('Reading list', [
 ('The tracker', a('Mathocalypse tracker', TRACKER) + '. ' + a('Quantifying the mathocalypse', QUANT) + '. ' + a('OpenAI bulk release (Wikipedia)', WIKI_BULK)),
 ('Primary repositories', a('openai/math', OAI_REPO) + '. ' + a('history', OAI_HIST) + '. ' + a('anthropics/formal-math', ANT_REPO) + '. ' + a('Palomar', PALOMAR) + '. ' + a('Comparator', COMPARATOR) + '. ' + a('Mathlib', MATHLIB4)),
 ('Expositions', a('Banks on Riemann', BANKS) + '. ' + a('Holtz', HOLTZ) + '. ' + a('Nielsen and Reyes on Köthe', NIELSEN_REYES) + '. ' + a('Gao on Jacobian', GAO_JAC) + '. ' + a('van den Essen', VDESSEN) + '. ' + a('Badea on invariant subspaces', BADEA)),
 ('Critiques', a('Navier–Stokes lost in translation', NS_LOST) + '. ' + a('Limits of the ETH refutation', DIAS_LIMA) + '. ' + a('Recombining earlier mathematics', ASKIANAKIS) + '. ' + a('Ghost SICs', KHODA)),
 ('Commentary', a('Nature on Riemann', NATURE_RH) + '. ' + a('Science Media Centre', SMC_RH) + '. ' + a('Fukui', FUKUI) + '. ' + a('Alweiss', ALWEISS) + '. ' + a('Tao, proofs and prompts', TAO_PPP) + '. ' + a('Computational Complexity blog', CC_BLOG)),
 ('Background', a('Clay: Riemann', CLAY_RH) + '. ' + a('Clay: Navier–Stokes', CLAY_NS) + '. ' + a('Clay: P vs NP', CLAY_PNP) + '. ' + a('FunSearch', FUNSEARCH) + '. ' + a('AlphaEvolve', ALPHAEVOLVE) + '. ' + a('Wang and Zahl on Kakeya', WANG_ZAHL)),
 ('In bitfilter', a('0.04 ETH', BF_ETH) + '. ' + a('0.07 ETH claim', BF_ETHCLAIM) + '. ' + a('1.01 Lean', BF_LEAN) + '. ' + a('1.08 Open problems in CS', BF_UNSOLVED) + '. ' + a('3.12 TLA+ and seL4', BF_TLA) + '. ' + a('4.12 Computational puzzles', BF_PUZZLES))])

sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.12, December 18, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Built on Damon Binder's Mathocalypse tracker as of its December 17, 2026 update; its public data file was read as data and is copied in scripts/demo72_tracker.json. Every entry was traced to the manuscripts, Lean files and announcements the tracker links, each checked for a live page on December 18, 2026, and to expositions, critiques and news found separately; arXiv identifiers were checked against the arXiv API and DOIs against Crossref. Results are reported as their authors and the tracker describe them; where we found conflicting accounts, as for Zauner's conjecture, the text says so. The manuscripts themselves were not refereed by us, and mathematical summaries are at the level of the abstracts, scope notes and expositions. Historical background comes from standard sources and the linked encyclopedia entries. Some news details, such as reactions quoted in Nature, are reported from secondary accounts. The demonstrations (scripts/demo72.py, figures scripts/art72.py) run in about two seconds.</dd>
    <dt>Left out</dt><dd>Results in the OpenAI repository that are not among the tracker's hundred, such as exotic four-spheres, VP versus VNP, Beal's conjecture and the Mumford–Tate conjecture, are mentioned only in passing. The page of Bhatt and Kollár on resolution of singularities refuses automated requests and was read through secondary reports. Nothing here is a judgment that a given proof is correct.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.12', 'December 18, 2026', TITLE, SUBTITLE, DESC, 'FORTY-ONE|OF A|HUNDRED', 'A ten-by-ten grid of squares, forty-one of them filled, beside a scatter of points drifting onto a single vertical line.', body)
os.makedirs(f'{ROOT}/issues/5/articles/12', exist_ok=True)
open(f'{ROOT}/issues/5/articles/12/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
