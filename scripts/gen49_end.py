# Assessment, glossary, reading list and colophon of article 4.01, run from gen49.py via exec().
h.part = None
table('Settled and open', ['Question', 'State of evidence', 'Main sources'], [
 ['Does Rust reduce memory-safety vulnerabilities?', 'Settled: by large factors in practice, not to zero', a('Android 2025', ANDROID25) + ', ' + a('Rust CVE study', XU_CVE)],
 ['Is safe Rust sound?', 'Proven for a core calculus; rustc has known soundness bugs', a('RustBelt', RUSTBELT) + ', ' + a('rustc soundness bugs', UNSOUND)],
 ['What may unsafe code do?', 'Converging: Tree Borrows and strict provenance, not yet official', a('Tree Borrows', TREE) + ', ' + a('Miri', MIRI)],
 ['Is Rust productive?', 'Industrial reports positive after a ramp-up of months', a('Google 2023', GOOGLE23) + ', ' + a('Zhu et al.', ZHU)],
 ['Compile times', 'A real cost; improving slowly', a('Survey 2025', PERFSURVEY) + ', ' + a('parallel front end', PARALLEL)],
 ['Async', 'Works and dominates servers; ergonomics still argued', a('Why async Rust?', WHYASYNC) + ', ' + a('critique', ASYNCBAD)],
 ['Can models write Rust?', 'Small functions often; repositories rarely; quality issues common', a('Rust-SWE-bench', RUSTSWE) + ', part 3'],
 ['Can models translate C to safe Rust?', 'Small programs yes; projects partly; checks often weak', a('CRUST-Bench', CRUSTBENCH) + ', ' + a('re-testing', RETEST)],
 ['Can translations be proven correct?', 'Early: refinement proofs for small programs', a('R2C2', R2C2)],
 ['Can agents audit unsafe code?', 'Promising: hundreds of real bugs found cheaply', a('Crustify audits', AUDITAGENT) + ', ' + a('Centrifuge', CENTRIFUGE)],
 ['Kernel Rust', 'Settled as permanent; scope still mostly drivers', a('LWN', LWN_END)],
 ['Polonius, new trait solver', 'In progress for years; partly shipped', a('Polonius', POLONIUS) + ', ' + a('1.84', R184)]])
essay('Assessment', 'ASSESSMENT', [
 "Rust has done what it set out to do: it is a practical systems language in which memory-safety bugs are confined to code explicitly marked unsafe, and the industrial evidence, from Android above all, shows the resulting reduction in vulnerabilities is large. What it costs is real too: a type system that takes months to become fluent in, compile times that remain the top complaint, an async model that splits the ecosystem, and a culture of many small dependencies whose unsafe code most users never see. The arguments of part 5 are mostly about whether those costs are worth paying for a given program, not about whether the guarantees hold.",
 "For people reviewing AI-generated Rust, the language is both a help and a trap. A help, because the compiler rejects a large class of errors and explains why in terms a model can act on; generated Rust that compiles, passes Clippy and has no unsafe code is free of the bugs that dominate C security advisories. A trap, because compiling is not the same as being right, and the shortcuts that make code compile (unwrap, clone, Arc&lt;Mutex&gt;, 'static, a quick unsafe block) are exactly the ones models take. The experiment in part 3 showed a small local model producing most of them, and the Cloudflare outage showed what one unwrap can do in production.",
 "The research frontier has moved to the edges the compiler does not reach. Translating C at scale is attracting the most effort and producing the most inflated numbers; the re-testing and refinement-proof work of 2026 is the corrective. The most promising use of models may be the least glamorous: writing contracts, harnesses and proofs for the unsafe code underneath everything, where a finding can be checked and a proof is checked by a machine. If that work continues at its 2026 pace, the residue of unsoundness that keeps Rust's guarantee conditional will shrink faster than it has in the language's first decade."])
shout('Closing', 'RUST|IN DEPTH')
lines('Glossary', [
 ('Ownership', 'Each value has one owner; when the owner goes out of scope, the value is dropped.'),
 ('Borrow', 'A reference to a value without taking ownership: shared (&T) or mutable (&mut T).'),
 ('Lifetime', 'The region of a program during which a reference is valid.'),
 ('Borrow checker', 'The compiler pass that enforces the borrowing rules, today on MIR (NLL).'),
 ('Trait', 'A set of methods a type can implement; used for generics, operators and markers such as Send.'),
 ('Monomorphization', 'Compiling a separate copy of generic code for each concrete type.'),
 ('Niche', 'An invalid bit pattern of a type that the compiler uses to store an enum tag.'),
 ('Unsafe', 'Code allowed to perform operations the compiler cannot check; the author must uphold the rules.'),
 ('Sound', 'Of an API: no use of it from safe code can cause undefined behavior.'),
 ('MIR', 'Mid-level intermediate representation: the control-flow graph rustc checks and optimizes.'),
 ('Polonius', 'A more precise, path-sensitive formulation of borrow checking, in development.'),
 ('Tree Borrows', 'A proposed aliasing model for unsafe Rust, implemented in Miri.'),
 ('Edition', 'An opt-in set of language changes, per crate, released every three years.'),
 ('Crate', 'Rust\'s unit of compilation and distribution.')])
lines('Reading list', [
 ('Learning', a('The Rust Programming Language', BOOK) + '. ' + a('Comprehensive Rust', COMPRUST) + '. ' + a('The Rustonomicon', NOMICON) + '. ' + a('The Reference', REFERENCE) + '. ' + a('Asynchronous Programming in Rust', ASYNCBOOK)),
 ('Compiler', a('rustc dev guide', DEVGUIDE) + '. ' + a('Introducing MIR', MIRBLOG) + '. ' + a('NLL RFC', NLLRFC) + '. ' + a('Polonius update', POLONIUS) + '. ' + a('Next-gen trait solving', SOLVER)),
 ('Performance', a('Rust Performance Book', PERFBOOK) + '. ' + a('Parallel front end', PARALLEL) + '. ' + a('LLD by default', LLD) + '. ' + a('std::simd', STDSIMD)),
 ('Semantics', a('RustBelt', RUSTBELT) + '. ' + a('Stacked Borrows', STACKED) + '. ' + a('Tree Borrows', TREE) + '. ' + a('Miri', MIRI) + '. ' + a('Oxide', OXIDE)),
 ('Verification', a('Kani', KANI) + '. ' + a('Prusti', PRUSTI) + '. ' + a('Creusot', CREUSOT) + '. ' + a('Aeneas', AENEAS) + '. ' + a('Flux', FLUX) + '. ' + a('Verifying the standard library', VERIFYSTD)),
 ('Empirical', a('Unsafe in practice', ASTRAUSKAS) + '. ' + a('Rust CVEs', XU_CVE) + '. ' + a('Learning challenges', ZHU) + '. ' + a('Rudra', RUDRA) + '. ' + a('rustc soundness bugs', UNSOUND)),
 ('Models', a('RustAssistant', RUSTASSIST) + '. ' + a('RustEvo²', RUSTEVO) + '. ' + a('Rust-SWE-bench', RUSTSWE) + '. ' + a('CRUST-Bench', CRUSTBENCH) + '. ' + a('Re-testing translations', RETEST) + '. ' + a('R2C2', R2C2) + '. ' + a('Centrifuge', CENTRIFUGE)),
 ('Debates', a('What color is your function?', COLOR) + '. ' + a('Why async Rust?', WHYASYNC) + '. ' + a('Rust kernel policy', RFLPOLICY) + '. ' + a('Memory-safe roadmaps', CISA_ROAD) + '. ' + a('Rust fact vs. fiction', GOOGLE23))])
LM = D.get('llm', {'model': 'qwen3.5:9b', 'n': 14})
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.01, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, documentation and reports linked throughout, with arXiv identifiers checked against arXiv, DOIs against Crossref and web addresses for a live page with the expected title. Reported numbers are the authors' own, and summaries of 2026 preprints are based on their abstracts. The demonstrations (scripts/demo49.py, sources in scripts/demo49/) used {D['rustc'].split(' (')[0]} and Apple clang on an Apple M4 laptop. The generation experiment used {LM['model']} through ollama at temperature 0 with thinking disabled, one sample per task, on {LM['n']} tasks with hidden tests (scripts/demo49_tasks.py); every reply is cached in scripts/demo49_runs.json. A harness bug in the first run (a duplicated import) was fixed and the experiment rerun on the same cached first attempts; part 3 reports both runs. With so few tasks and one small model, its numbers illustrate patterns and do not measure models in general.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.01', 'December 15, 2026', 'Rust in depth: ownership, the ecosystem, AI-generated Rust, the debates and the compiler\'s internals',
 'An introduction to Rust and its ecosystem; a guide to reviewing AI-generated Rust without writing it; research on language models and Rust, from C-to-Rust translation to agents that audit unsafe code; the arguments over async, compile times, the Linux kernel, governance and memory-safety policy; and a hacker\'s guide to MIR, borrow checking, Polonius, the trait solver, monomorphization, layout, aliasing models, Miri, panics, allocators, performance and verification, with small experiments',
 'Article 4.01 of bitfilter: Rust in depth. Ownership, borrowing, lifetimes, traits, enums, errors and unsafe; editions through 2024; Cargo, crates.io, tokio, serde, axum, rayon, clippy and Miri; Ferrocene and the FLS; Rust in Linux, Windows, Android and Chrome; reviewing AI-generated Rust; C-to-Rust translation (TRACTOR, C2Rust, Crown, FLOURINE, VERT, Syzygy, SACTOR, CRUST-Bench, R2C2); async, compile times, the kernel disputes, governance, CISA and ONCD, C++ profiles and Zig; MIR, NLL, Polonius, the next-generation trait solver, monomorphization, Cranelift, niches, Stacked and Tree Borrows, panics and allocators; SIMD, PGO and BOLT; RustBelt, Kani, Prusti, Creusot, Verus, Aeneas and Flux.',
 'RUST|IN DEPTH', 'A tree of boxes that own boxes; faint lines are shared borrows, and one bright path is the single mutable borrow.', body)
os.makedirs(f'{ROOT}/issues/4/articles/01', exist_ok=True)
open(f'{ROOT}/issues/4/articles/01/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
