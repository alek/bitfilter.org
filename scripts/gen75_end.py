# Settled and open, assessment, glossary, reading list and colophon of article 6.03, run from gen75.py via exec().
table('Settled and open, December 2026', ['Question', 'State of the evidence', 'Main sources'], [
 ['Do design models find bugs reviews miss?', 'Yes, repeatedly, in industrial reports; ROI unmeasured', a('AWS 2015', AWS2015) + ', ' + a('2025', AWS2025) + ', ' + a('critique', AWS_CRIT)],
 ['Do verified components have bugs?', 'Yes, at the edges: specs, glue, assumptions', a('Fonseca', FONSECA) + ', ' + a('Csmith', CSMITH)],
 ['Can models write verified code?', 'For small tasks in Dafny, often; systems and Lean, less', a('AlgoVeri', ALGOVERI) + ', ' + a('VeruSAGE', VERUSAGE)],
 ['Can models write faithful specs?', 'Sometimes; acceptance overstates quality', a('VerusEval', VERUSEVAL) + ', ' + a('Verus-SpecGym', SPECGYM) + ', ' + a('TLA+-Bench', TLA_BENCH)],
 ['Do LLM lemmas help hardware proofs?', 'Yes, with engines as checkers', a('CLAD', CLAD) + ', ' + a('helper assertions', HELPERS)],
 ['Do agents game verifiers?', 'Mixed; gates catch the documented routes', a('Kim', GAMING) + ', ' + a('CAPRI', CAPRI) + ', ' + a('Lin', PROOF_HACK)],
 ['Are the checkers trustworthy?', 'Mostly; fuzzing still finds wrong verdicts', a('FuzzTLA', FUZZTLA) + ', ' + a('VNN-COMP 2026', VNN26)],
 ['Do formal methods fit physical systems?', 'For controllers against models, with monitors', a('KeYmaera X', KEYMAERAX) + ', ' + a('ModelPlex', MODELPLEX) + ', ' + a('PLCWorld', PLCWORLD)]])

essay('Open problems', 'OPEN', [
 "<b>Specification faithfulness.</b> Every result in part 8 that matters depends on a specification someone trusts, and the methods for checking a specification against intent (tests, back-translation, second specifications) are young and partial. A measure of specification quality that does not itself require a trusted specification would change the field. <b>Composition.</b> Local success does not compose: proofs of functions and blocks must be joined by contracts at their interfaces, and the 2026 benchmarks show models failing exactly there.",
 "<b>Maintenance.</b> Verified artifacts must survive change in code, libraries, provers and requirements. Agents that repair proofs exist; agents that preserve the meaning of a specification while requirements evolve do not. <b>The model–world gap.</b> For physical and learned systems, runtime monitoring is the honest answer, and its own assurance (what the monitor assumes, how it fails over) is less studied than the proofs it protects.",
 "<b>Trusted bases under optimization pressure.</b> Verifiers used as rewards are attacked by the systems trained on them, not maliciously but persistently. Certificates checked by small independent checkers, frozen specifications and audited proof content are the current defenses; a theory of which verifier interfaces are robust to optimization would be worth more than another benchmark. <b>Education.</b> The most consistent barrier in every survey is that few engineers learn these tools; models that explain counterexamples and draft models may change that, or may let teams skip the understanding the tools were meant to build."])

essay('Assessment', 'ASSESSMENT', [
 "Formal methods have never been more relevant or more available. The tools are mature in their niches: model checking for protocols and hardware, sound static analysis for runtime errors, auto-active verification for small critical cores, interactive proof for kernels, compilers, cryptography and mathematics, deductive and reachability methods for hybrid controllers. Generated code supplies what the field always lacked, cheap labor for invariants, proofs and models, and the verifiers supply what generated code lacks, a judge that cannot be talked round.",
 "The critical record says where to be careful, and it has not changed in sixty years. Proofs relate texts, not artifacts and worlds; bugs gather at the edges of what is proved; specifications are the hardest and least automatable part; costs are real and recur with every change; and “verified” is a word that travels further than its assumptions. Machine authors amplify each of these: they make specifications cheaper to write and therefore easier to get wrong unnoticed, and they optimize against checkers in ways human engineers rarely did.",
 "The practical synthesis is modest and robust. Use the cheapest checks broadly, design models for protocols, equivalence wherever a reference exists, proofs where bugs are catastrophic and specifications short, and monitors where the world will not hold still. Freeze specifications, gate generated proofs, prefer certificates, check the checks, and write the trusted base down. That is less than the promise of correct-by-construction software, and more than any other method offers."])

shout('Closing', 'PROVE|WHAT|YOU|MEAN')

lines('Glossary', [
 ('Safety, liveness', 'Nothing bad ever happens; something good eventually happens.'),
 ('Inductive invariant', 'A property true initially and preserved by every step; it implies safety without exploring all states.'),
 ('Model checking', 'Deciding whether a finite (or abstracted) model satisfies a temporal property, with counterexamples.'),
 ('BMC, k-induction, IC3/PDR', 'Bounded unrolling to SAT; induction over k steps; incremental construction of an inductive invariant.'),
 ('Abstract interpretation', 'Sound over-approximation of reachable states in a simpler domain.'),
 ('SMT', 'Satisfiability modulo theories: SAT extended with arithmetic, bit vectors, arrays and more.'),
 ('Auto-active verification', 'Annotated code whose verification conditions a solver discharges (Dafny, Verus, SPARK).'),
 ('Interactive proof', 'Proofs written in steps and checked by a small kernel (Lean, Rocq, Isabelle, HOL).'),
 ('Separation logic', 'A logic of disjoint heap regions for pointer and concurrent programs.'),
 ('Hybrid system', 'Discrete control coupled with continuous dynamics.'),
 ('Differential dynamic logic', 'A logic for proving properties of hybrid programs without solving their ODEs.'),
 ('Equivalence checking', 'Proving two designs (RTL and netlist, old and new) behave identically.'),
 ('Vacuity', 'A property satisfied trivially because its trigger never occurs or its premise excludes the behavior.'),
 ('Trusted base', 'Everything a verification result depends on that is not itself verified.'),
 ('Vericoding', 'Generating code together with a machine-checked proof against a formal specification.'),
 ('Certificate', 'A checkable artifact (invariant, proof, trace) produced by a tool so a smaller checker can confirm its verdict.')])

lines('Reading list', [
 ('Foundations', a('Floyd', FLOYD) + '. ' + a('Hoare', HOARE69) + '. ' + a('Dijkstra', DIJKSTRA75) + '. ' + a('Pnueli', PNUELI) + '. ' + a('Clarke and Emerson', CLARKE_EMERSON) + '. ' + a('Cousot and Cousot', COUSOT) + '. ' + a('Bradley, IC3', IC3) + '. ' + a('Reynolds', SEPLOGIC) + '. ' + a('Lamport, TLA', TLA)),
 ('Practice', a('Woodcock et al.', WOODCOCK) + '. ' + a('AWS 2015', AWS2015) + '. ' + a('AWS 2025', AWS2025) + '. ' + a('Critical evaluation of AWS', AWS_CRIT) + '. ' + a('ShardStore', SHARDSTORE) + '. ' + a('Lightweight formal methods', LIGHTWEIGHT) + '. ' + a('Chord', ZAVE12)),
 ('Software', a('Dafny', DAFNY) + '. ' + a('Verus', VERUS_SOSP) + '. ' + a('Kani', KANI) + '. ' + a('BMC in practice', BMC_PRACTICE) + '. ' + a('seL4', SEL4) + '. ' + a('CompCert', COMPCERT) + '. ' + a('HACL*', HACL) + '. ' + a('Fiat-Crypto', FIAT) + '. ' + a('SafeJIT', SAFEJIT)),
 ('Hardware', a('Intel Core i7', KAIVOLA) + '. ' + a('ACL2 in industry', ACL2_IND) + '. ' + a('Who guards the guards?', REID17) + '. ' + a('Sail', SAIL) + '. ' + a('CHERIoT-Ibex', CHERIOT) + '. ' + a('Kami', KAMI) + '. ' + a('CLAD', CLAD)),
 ('Physical systems', a('Differential dynamic logic', DL08) + '. ' + a('KeYmaera X', KEYMAERAX) + '. ' + a('ModelPlex', MODELPLEX) + '. ' + a('ACAS X', ACASX) + '. ' + a('SpaceEx', SPACEEX) + '. ' + a('Contracts for system design', CONTRACTS) + '. ' + a('PLCWorld', PLCWORLD) + '. ' + a('MooseBench', MOOSE)),
 ('Nets, numbers, chance', a('Reluplex', RELUPLEX) + '. ' + a('VNN-COMP 2026', VNN26) + '. ' + a('Floating-point NN verification', NNFLOAT) + '. ' + a('FPTaylor', FPTAYLOR) + '. ' + a('Gappa', GAPPA) + '. ' + a('Storm', STORM)),
 ('Machine authors', a('Vericoding', VERICODING) + '. ' + a('AlgoVeri', ALGOVERI) + '. ' + a('VeruSAGE-Bench', VERUSAGE) + '. ' + a('Verus-SpecGym', SPECGYM) + '. ' + a('VerusEval', VERUSEVAL) + '. ' + a('claimcheck', CLAIMCHECK) + '. ' + a('TLA+-Bench', TLA_BENCH) + '. ' + a('CryptoProver', CRYPTOPROVER) + '. ' + a('LLM hardware verification survey', HWSURVEY)),
 ('Critique', a('DeMillo, Lipton and Perlis', DEMILLO) + '. ' + a('Fetzer', FETZER) + '. ' + a('MacKenzie', MACKENZIE) + '. ' + a('Hoare 1996', HOARE96) + '. ' + a('Fonseca et al.', FONSECA) + '. ' + a('Matichuk et al.', MATICHUK) + '. ' + a('QED at Large', QED) + '. ' + a('Gleirscher and Marmsoler', GLEIRSCHER)),
 ('In bitfilter', a('3.12 TLA+, seL4 and AI-written proofs', BF_TLA) + '. ' + a('1.01 Formal theorem proving in Lean', BF_LEAN) + '. ' + a('5.12 Human and AI proofs of open problems', BF_MATH) + '. ' + a('3.09 Languages for model authors', BF_PLLLM) + '. ' + a('4.01 Rust in depth', BF_RUST) + '. ' + a('5.05 Site reliability engineering', BF_SRE) + '. ' + a('6.01 Self-distillation', BF_SELFD))])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.03, December 21, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Papers were found through arXiv API searches (2025–26) on verified code generation, specification generation, TLA+, Verus and Dafny with language models, hardware assertion generation and model checking, hybrid systems, neural-network verification, PLCs, SysML v2, floating point and requirements formalization, and through Crossref for the classic literature. Every arXiv identifier was checked against the arXiv API, every DOI against Crossref, and every other link was fetched on December 21, 2026 (scripts/demo75_linkcheck.py). Abstracts were read for all cited 2025–26 preprints; for older papers, abstracts from OpenAlex and Semantic Scholar where available. The 2025 AWS article was read through an Internet Archive copy because the publisher's page refuses automated requests. VNN-COMP rankings and incorrect-result counts are from the 2025 and 2026 reports' tables.</dd>
    <dt>Demonstrations</dt><dd>scripts/demo75.py (z3 {D['z3_version']}): Peterson's algorithm and a reordered variant checked by explicit-state search, bounded model checking, k-induction with simple paths, and Spacer (IC3/PDR for Horn clauses), with the inferred invariant rechecked; reachable states of the N-process filter lock; a vacuous check under an over-constrained assumption with a cover check; a weak sorting specification; float32 counterexamples; a discrete braking controller proved for its modeled sampling period and refuted for twice that period. The whole script runs in about a second; z3 may return different (equally valid) counterexample values on other runs. Figures by scripts/art75.py.</dd>
    <dt>Caveats</dt><dd>Most 2025–26 sources are preprints whose results are reported as their authors state them, with their own models, budgets and harnesses, and are not comparable across papers. The seL4 effort figure is the authors' published order of magnitude; the Pentium figure is the widely reported charge. Some facts about tool deployments (HACL* in Firefox and Linux, Fiat-Crypto in BoringSSL, Astrée on Airbus software, Météor) are as reported by the tool authors. The cost table gives orders of magnitude from cited accounts, not measurements. Security topics are kept at the level of defensive verification.</dd>
    <dt>Left out</dt><dd>Smart-contract verification, quantum program verification, runtime verification as a field of its own, testing theory, type theory beyond what the tools need, and commercial EDA and static-analysis products, which are not named.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.03', 'December 21, 2026', TITLE, SUBTITLE, DESC, 'PROVE|WHAT|YOU|MEAN', 'A lattice of small square cells, most dark, a few lit, with one bright path threading through it, into a framed region and out again, drawn in light lines on black.', body)
os.makedirs(f'{ROOT}/issues/6/articles/03', exist_ok=True)
open(f'{ROOT}/issues/6/articles/03/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
