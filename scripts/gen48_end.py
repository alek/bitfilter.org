# Assessment, glossary, reading list and colophon of article 3.12, run from gen48.py via exec().
opener(11, 'Assessment', 'STATE', 'What is settled, what is open.')
table('Settled and open', ['Question', 'State of evidence', 'Main sources'], [
 ['Do design specifications find real bugs?', 'Settled for distributed protocols, at companies that publish', a('AWS 2015', AWS15) + ', ' + a('Cosmos DB', COSMOS) + ', ' + a('CCF', CCF)],
 ['Do they pay off in general?', 'Open: the public evidence is selective', a('Woodcock and Larsen', AWS_CRIT)],
 ['Can specs be kept in sync with code?', 'Increasingly: trace validation and model-based testing work in CI', a('Trace validation', TRACEVAL) + ', ' + a('MongoDB', MONGO)],
 ['Can a general-purpose kernel be fully verified?', 'Settled: yes, at high cost', a('seL4', SEL4_14)],
 ['Can it be done cheaply?', 'Much cheaper with Rust and Verus; automation needs design restraint', a('Atmosphere', ATMO) + ', ' + a('Hyperkernel', HYPERKERNEL)],
 ['Can models prove lemmas in real projects?', 'Yes, a majority of seL4 benchmark lemmas by 2026', a('Neuro-symbolic search', STEPWISE) + ', ' + a('AutoReal', AUTOREAL)],
 ['Can agents verify a whole kernel?', 'One case: xv6, with experts designing the proof', a('MachCSL', MACHCSL)],
 ['Can models maintain proofs as code changes?', 'Early evidence: upstream-accepted repairs', a('KVerus', KVERUS)],
 ['Can models write good specifications?', 'Not yet: syntax yes, semantics and invariants poorly', a('SysMoBench', SYSMO) + ', ' + a('NL2TLA', NL2TLA)],
 ['Should microservice code be proved?', 'Rarely; protocols and contracts, yes', a('AWS 2025', AWS25) + ', part 8'],
 ['Do timing channels have verified defenses?', 'Open research', a('Time protection', TIMEPROT)]])
essay('Assessment', 'ASSESSMENT', [
 "TLA+ and its relatives have earned a place in industrial practice for one job: finding design bugs in concurrent and distributed systems before they are built. The evidence is strongest where it is published, at Amazon, Microsoft and MongoDB, and the honest reading, as Woodcock and Larsen argue, is that it shows formal methods can pay off on hard problems in motivated hands, not that they always do. The practical frontier is connecting specifications to running code through traces and tests, and that frontier moved a long way between 2020 and 2026.",
 "Kernel verification has moved further. seL4 proved in 2009 that a general-purpose microkernel can be verified down to its code and later its binary, at a cost few could pay. Since then the cost has fallen in two steps: languages and tools such as Rust and Verus brought proof ratios down by an order of magnitude, and in 2025 and 2026 language-model agents began to write and maintain the proofs themselves, from three-quarters of seL4 benchmark lemmas to an entire concurrent Unix kernel verified against its instruction set. For microservices the same tools apply to protocols and contracts, not to code, and that is where teams should spend the effort.",
 "What has not moved is the need for people who know what the system should do. Every result in part 9 that worked had experts writing the plan, the layers and the specifications; every result that measured AI-written specifications found them unreliable. Kernels that were too expensive to verify in the 1990s are now within reach of small teams. Whether they are verified against the right specification is still a human responsibility."])
shout('Closing', 'SPECIFY|THEN PROVE')
lines('Glossary', [
 ('TLA+', 'Lamport\'s specification language: set theory plus the Temporal Logic of Actions.'),
 ('TLC, Apalache', 'Explicit-state and symbolic model checkers for TLA+.'),
 ('TLAPS', 'The TLA+ Proof System, for checked hierarchical proofs.'),
 ('PlusCal', 'An algorithm language that translates to TLA+.'),
 ('P', 'A language of communicating state machines with a systematic tester, used at Microsoft and Amazon.'),
 ('Inductive invariant', 'A property that holds initially and is preserved by every step, used to prove safety.'),
 ('Refinement', 'Every behavior of a concrete system is allowed by an abstract one.'),
 ('Microkernel', 'A kernel that provides only address spaces, threads, IPC and minimal scheduling; everything else runs in user mode.'),
 ('Capability', 'An unforgeable token that grants specific rights to a kernel object.'),
 ('Translation validation', 'Proving that one compiled output refines its source, instead of verifying the compiler.'),
 ('Separation logic', 'A logic for reasoning about programs that manipulate memory, extended by Iris to concurrency.'),
 ('Push-button verification', 'Verification without hand-written proofs, usually by an SMT solver over a restricted design.'),
 ('Framekernel', 'A kernel in one address space whose unsafe code is confined to a small framework.'),
 ('Trace validation', 'Checking recorded executions of a real system against a specification.'),
 ('Vacuous specification', 'A property that holds of wrong systems, so proving it shows little.')])
lines('Reading list', [
 ('TLA+', a('Specifying Systems', SPECSYS) + '. ' + a('Learn TLA+', LEARNTLA) + '. ' + a('TLA+ examples', TLAEX) + '. ' + a('Who builds a house without drawing blueprints?', BLUEPRINTS)),
 ('Industry', a('AWS 2015', AWS15) + '. ' + a('AWS 2025', AWS25) + '. ' + a('A critical evaluation', AWS_CRIT) + '. ' + a('Cosmos DB', COSMOS) + '. ' + a('Smart casual verification', CCF) + '. ' + a('ShardStore', SHARDSTORE)),
 ('Other tools', a('P', PWEB) + '. ' + a('Alloy', ALLOY) + '. ' + a('Ivy', IVY) + '. ' + a('IronFleet', IRONFLEET) + '. ' + a('FoundationDB', FDB) + '. ' + a('QED at Large', QED)),
 ('Microkernels', a('Liedtke 1995', LIEDTKE95) + '. ' + a('Härtig et al. 1997', HARTIG97) + '. ' + a('From L3 to seL4', L4LESSONS) + '. ' + a('HongMeng', HONGMENG)),
 ('seL4', a('SOSP 2009', SEL4_09) + '. ' + a('TOCS 2014', SEL4_14) + '. ' + a('White paper', SEL4_WP) + '. ' + a('Translation validation', SEL4_TV) + '. ' + a('Proof cost', MATICHUK)),
 ('Other kernels', a('CertiKOS', CERTIKOS16) + '. ' + a('Hyperkernel', HYPERKERNEL) + '. ' + a('SeKVM', SEKVM) + '. ' + a('Verus', VERUS24) + '. ' + a('Atmosphere', ATMO) + '. ' + a('Asterinas', ASTERINAS)),
 ('AI and proofs', a('Baldur', BALDUR) + '. ' + a('Neuro-symbolic seL4 proofs', STEPWISE) + '. ' + a('VeruSAGE-Bench', VERUSAGE) + '. ' + a('KVerus', KVERUS) + '. ' + a('xv6 with agents', MACHCSL)),
 ('AI and specifications', a('SysMoBench', SYSMO) + '. ' + a('NL-to-TLA+', NL2TLA) + '. ' + a('TLA-Prover', TLAPROVER) + '. ' + a('IC3Syn', IC3SYN) + '. ' + a('Can LLMs perform synthesis?', LLMSYNTH))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.12, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, documentation and tools linked throughout; reported numbers are the authors' own, and arXiv identifiers, DOIs and links were checked on December 15, 2026. The demonstration (scripts/demo48.py) is a breadth-first explicit-state model checker written for this article in Python; the TLA+ text in part 2 is an illustration and was not run through TLC, because no Java runtime was available. The invariant-writing test used qwen3.5:9b through ollama at temperature 0 with thinking disabled, one sample per prompt, with one repair round after a syntax or runtime error and one after a counterexample; replies are cached in scripts/demo48_runs.json. Two changes were made to that harness during the work: the first version described the state as a positional tuple, and its three replies failed to run (two syntax errors, and one error caused by the scoping bug below), so the description was changed to named fields and the run repeated with fresh replies; and a scoping bug hid Python's built-in functions from generator expressions in the candidates, which was fixed and the cached first replies re-evaluated. Figures were drawn by scripts/art48.py.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.12', 'December 15, 2026', 'TLA+, seL4 and AI-written proofs: specifying distributed systems, verifying microkernels and what transfers to microservices',
 'TLA+ and its tools in industry, P, Alloy, Ivy and deterministic simulation, proof assistants, the history of microkernels from Mach and L4 to seL4\'s proofs and their cost, CertiKOS, push-button verification, verified hypervisors and file systems, Rust kernels verified with Verus, what formal methods offer microservices, and the 2023–2026 research on language models writing proofs and specifications, from seL4 lemmas to an agent-verified xv6 kernel, with a small model-checking demonstration',
 'Article 3.12 of bitfilter: TLA+, formal verification and microkernels in the age of AI. TLA+, TLC, Apalache, TLAPS, PlusCal, the TLA+ Foundation, AWS, Azure Cosmos DB, MongoDB, CCF, trace validation, P, Alloy, Ivy, FoundationDB, Isabelle, Rocq, F*, Dafny, Verus, Mach, L4, seL4, CertiKOS, Hyperkernel, Serval, Komodo, SeKVM, VeriSMo, FSCQ, Atmosphere, Asterinas, the Rust standard library, choreographies, Baldur, Rango, Selene, FVEL, AutoReal, VeruSAGE, KVerus, MachCSL and xv6, SysMoBench, TLA-Prover and IC3Syn.',
 'VERIFIED|KERNELS', 'Rows of dots joined by thin lines: every reachable state of a small payment protocol, laid out by distance from the start.', body)
os.makedirs(f'{ROOT}/issues/3/articles/12', exist_ok=True)
open(f'{ROOT}/issues/3/articles/12/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
