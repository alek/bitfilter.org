# Part 12 (critique), settled and open questions, open problems, assessment, glossary, reading list and colophon
# of article 7.02, run from gen87.py.

opener(12, 'What is still wrong', 'SECOND|CLASS', 'The criticisms that survive Wasm 3.0: web integration, the myths, debugging, fragmentation and the capacity of the standards process.')

essay('Second-class on the web', 'GLUE', [
 "The most important criticism of WebAssembly in 2026 came from one of its own engines. In " + a('Why is WebAssembly a second-class language on the web?', MOZ_2026) + " (February 2026, expanded from a talk at the 2025 CG meeting in Munich), Mozilla's Ryan Hunt argues that nine years of language features have not changed the basic layering: JavaScript talks to the web platform, and Wasm talks to JavaScript. Loading a module takes an arcane sequence of JS API calls (ESM integration, which Firefox is implementing, will fix that part); calling any Web API, even <code>console.log</code>, requires generated glue code that re-encodes strings, allocates JavaScript objects and copies structures, at a cost paid on every call and in build complexity that differs for every source language.",
 "His conclusion is that this is why Wasm is a power-user feature: the developer experience has a wall at the start that only large projects can justify climbing, so the format's users are large companies with large codebases, the same pattern the case studies of Part 8 show. His proposed fix is to use WebAssembly components, with WIT descriptions of Web APIs, so that engines could bind Wasm to the platform directly and toolchains could stop generating language-specific glue. It is the first serious plan to answer the oldest question asked about Wasm (\"when will it get DOM access?\"), and it depends on the component model, which the browsers have not adopted and some of the CG has opposed.",
 "The alternative path is the one the CG has actually been taking: make the boundary cheaper rather than remove it. JS string builtins let Wasm operate on JavaScript strings without copying; custom descriptors let Wasm GC objects carry JavaScript prototypes and methods; JSPI lets Wasm wait on promises; V8 inlines JavaScript into Wasm and back in its optimizing tier. Each removes one reason for glue. Whether a sequence of such proposals adds up to first-class status, or whether only a component-based binding layer can, is the main strategic question for Wasm on the web."])

essay('Myths and real limits', 'MYTHS', [
 f"<b>\"Near-native speed.\"</b> Sometimes; for well-optimized numeric code on a 32-bit memory, close; for large applications the measured gap was 45–55 percent in 2019, has narrowed since, and depends on the engine, the tier and the kernel. Our measurement in one loop gave 0 percent bounds-check overhead with guard regions and {SCAN_PEN:.0f} percent without, and 64-bit memories cost {SCAN64_PEN:.0f} percent there. <b>\"Faster than JavaScript.\"</b> For compute-heavy code usually, but the boundary costs, the startup cost of large modules and the quality of JavaScript JITs make it workload-specific, and Google Sheets needed a year of engine work for its WasmGC port to beat its JavaScript one. <b>\"The new container.\"</b> For short-lived single-language functions written for it, yes; for existing POSIX software, no, which is why WASIX and WALI exist.",
 "<b>Debugging and observability</b> remain the most common practical complaint. DWARF in Chrome DevTools works for C and C++ through an extension, other engines lag, GC languages rely on source maps, and production profiling crosses JavaScript, Wasm and native frames with uneven tool support; the 2026 research on " + a('instrumentation', WHAMM) + " and " + a('portable tooling via components', INSTRUMENT) + " exists because the problem is real. <b>Fragmentation</b> is the other: a binary built with Emscripten for the web, one built for WASI 0.1, one for WASIX, a 0.2 component and a 0.3 component are five different deployment targets, and a library author has to choose.",
 f"<b>The process itself</b> is under strain. Our reading of the notes shows median attendance at Community Group calls around 40 in 2021–25 and {ATT['2026']:.0f} in 2026, many 2026 calls without written notes, and a handful of people (the champions in the tables of Parts 3 and 4) carrying most proposals; RedMonk's Kate Holterhoff, writing about 3.0, described an " + a('identity crisis', REDMONK) + " and a specification that had seemed to stall after its fast start in 2015–17. Against that, five proposals advanced phases in 2026 and the record shows a group that votes openly, records its dissent, and reverses itself when the evidence changes (exnref, subtyping). Few standards bodies are this legible; the risk is less dysfunction than dependence on a small number of employers."])

table('Settled and open, December 2026', ['Question', 'State of evidence', 'Main sources'], [
 ['Does Wasm sandbox untrusted code well?', 'Yes, for the host; engine bugs aside', a('RLBox', RLBOX) + ', ' + a('VeriWasm', VERIWASM)],
 ['Does Wasm protect a C program from its own bugs?', 'No; fewer mitigations than native', a('Lehmann et al.', EVERYTHING_OLD)],
 ['Is the spec sound?', 'Yes for 1.0, mechanized; 3.0 via SpecTec', a('Watt', WATT_CPP) + ', ' + a('SpecTec', SPECTEC)],
 ['Is Wasm near-native?', 'For kernels; large apps measured 45–55% slower in 2019', a('Not So Fast', NOTSOFAST)],
 ['Is memory64 worth it?', 'Only above 4 GB; 10–100% slower', a('SpiderMonkey', MEM64_SM) + '; this article'],
 ['Do GC languages work well?', 'Yes after engine work; Sheets 2× faster than JS', a('web.dev', SHEETS)],
 ['Is stack switching worth it?', 'Likely; wins as stacks deepen', a('Evaluation', STACKSW_EVAL)],
 ['Will components reach the browser?', 'Open; argued for by Mozilla', a('Hunt', MOZ_2026)],
 ['Is Wasm a container replacement?', 'For some edge functions only', a('Lumos', LUMOS) + ', ' + a('isolation study', RESISO)],
 ['Can Spectre be stopped in-process?', 'Only at large cost', a('Swivel', SWIVEL)]])

lines('Open problems', [
 ('Web integration', 'Direct bindings to Web APIs without JavaScript glue, through components or a sequence of builtins.'),
 ('Shared-everything threads', 'Threads that share GC objects and tables, reconciled with JavaScript\'s single-threaded object model.'),
 ('64-bit performance', 'Bounds checks for 64-bit memories without a 10–100 percent penalty: hardware support, range analysis, or memory-tagging schemes like Cage.'),
 ('Memory safety inside modules', 'Bringing ASLR-like, canary and tagging defenses to linear memory without breaking determinism.'),
 ('Cross-heap cycles', 'Collecting cycles between linear-memory objects, Wasm GC objects and JavaScript objects.'),
 ('Debugging GC languages', 'Source-level debugging and profiling for code whose objects live in the engine\'s heap.'),
 ('Representative benchmarks', 'Workloads recorded from real applications, as Wasm-R3 does, for every engine and use case.'),
 ('Verified engines', 'Extending Crocus-style verification from instruction selection to whole optimizing tiers.'),
 ('Governance', 'A component model and WASI that both browser and server constituencies accept.')])

essay('Assessment', 'ASSESSMENT', [
 "WebAssembly at the end of 2026 is a success that does not look like the one first promised. It did not replace JavaScript, and on the web it remains a tool for large ports and hot paths. It did become something rarer: a portable, formally specified, efficiently compilable instruction set with a sandbox that the major engines implement compatibly, which turned out to be useful almost everywhere except where its designers first aimed it. Databases, proxies, edge clouds, avionics researchers, smart-contract chains, garbage-collected languages and demosceners all use it for the same reason: it is the one binary format everyone has agreed to run.",
 "The standard's process deserves more credit than it gets. It is slow (a median year and a half in phase 3) because it requires two engines, a formal semantics, a reference implementation and a test suite before anything ships; it has made reversals that a less open body would have avoided at the cost of worse designs; and its records are public down to the vote counts. Its weaknesses are concentration (a few employers fund most of the work) and a split constituency, browsers and servers, that has produced the sharpest disputes, over strings, WASI and components.",
 "The research picture is mature. The semantics is mechanized and the spec is generated; compilers are checked by verifiers; engines are fuzzed continuously and differentially; the measurement literature has moved from \"near-native\" slogans to recorded real-world benchmarks. What remains hard is what was always hard: memory safety for the programs inside the sandbox, Spectre between tenants in one process, threads with shared objects, and making a low-level format pleasant for ordinary developers. Nine years in, those are the right problems to have."])

shout('Closing', 'ONE|BINARY|EVERYWHERE')

lines('Glossary', [
 ('MVP', 'The minimum viable product: the 2017 first version of WebAssembly.'),
 ('Linear memory', 'A module\'s contiguous, bounds-checked byte array, where C, C++ and Rust keep their heaps and stacks.'),
 ('Guard region', 'Reserved, unmapped address space after a memory, so that out-of-bounds accesses fault instead of needing explicit checks.'),
 ('Liftoff, Turbofan, Turboshaft', 'V8\'s single-pass baseline compiler; its optimizing compiler; the control-flow-graph IR that optimizing compiler now uses.'),
 ('BBQ, OMG, IPInt', 'JavaScriptCore\'s baseline and optimizing Wasm compilers, and its in-place interpreter.'),
 ('Cranelift, ISLE, Winch, Pulley', 'Wasmtime\'s optimizing code generator, its instruction-selection rule language, its baseline compiler and its portable interpreter.'),
 ('WasmGC', 'The garbage-collection extension: struct and array types managed by the engine.'),
 ('exnref', 'A first-class reference to a caught exception, central to the 2023 redesign of exception handling.'),
 ('JSPI', 'JavaScript Promise Integration: suspending Wasm while a JavaScript promise resolves.'),
 ('WasmFX, stack switching', 'Typed continuations for coroutines, generators, async and effect handlers.'),
 ('WASI', 'The WebAssembly System Interface: 0.1 (POSIX-like), 0.2 (components), 0.3 (native async).'),
 ('Component model, WIT', 'A shared-nothing way to link modules from different languages, and its interface definition language.'),
 ('Phases 0–5', 'The CG\'s process from idea to standard; phase 4 hands a proposal to the Working Group.'),
 ('Relooper', 'The algorithm that turns arbitrary control flow into Wasm\'s structured blocks and loops.'),
 ('Sizecoding', 'Writing programs that fit in a fixed tiny size, such as 256 bytes or 4 kilobytes.')])

lines('Reading list', [
 ('Foundations', a('Haas et al., PLDI 2017', HAAS) + '. ' + a('Design rationale', DESIGN_RATIONALE) + '. ' + a('Specification', SPEC) + '. ' + a('Beyond Relooper', RELOOPER_RAMSEY) + '. ' + a('Lin Clark\'s cartoon intro', CARTOON) + '.'),
 ('Formal', a('Watt, CPP 2018', WATT_CPP) + '. ' + a('Iris-Wasm', IRISWASM) + '. ' + a('SpecTec', SPECTEC) + '. ' + a('Weakening WebAssembly', WEAKENING) + '. ' + a('CT-Wasm', CTWASM) + '.'),
 ('Process', a('Proposals', PROPOSALS) + '. ' + a('Phases', PHASES) + '. ' + a('Meeting notes', MEETINGS) + '. ' + a('Requiem for a stringref', STRINGREF_REQUIEM) + '. ' + a('AssemblyScript\'s objections', AS_OBJ) + '.'),
 ('Language', a('Wasm 3.0', WASM3) + '. ' + a('WasmFX', WASMFX) + '. ' + a('Evaluating stack switching', STACKSW_EVAL) + '. ' + a('Is Memory64 worth using?', MEM64_SM) + '. ' + a('JSPI', JSPI_NEWAPI) + '.'),
 ('Engines', a('Liftoff', LIFTOFF) + '. ' + a('Dynamic tiering', V8_TIERING) + '. ' + a('Leaving the Sea of Nodes', V8_SON) + '. ' + a('Speculative optimizations', V8_SPEC) + '. ' + a('In-place interpreter', INPLACE) + '. ' + a('Whose baseline compiler?', BASELINE) + '.'),
 ('Runtimes and WASI', a('Cranelift ISLE', ISLE) + '. ' + a('Security in Wasmtime', WT_SECURITY) + '. ' + a('Crocus', CROCUS) + '. ' + a('WASI 0.3', WASI_P3) + '. ' + a('Component model', CM_DOCS) + '. ' + a('Second-class language', MOZ_2026) + '.'),
 ('Security', a('Everything Old is New Again', EVERYTHING_OLD) + '. ' + a('RLBox', RLBOX) + '. ' + a('Swivel', SWIVEL) + '. ' + a('VeriWasm', VERIWASM) + '. ' + a('vWasm', VWASM) + '. ' + a('Real-world binaries', REALWORLD) + '. ' + a('SoK', SOK_ANALYSIS) + '.'),
 ('Performance', a('Not So Fast', NOTSOFAST) + '. ' + a('Yan et al.', IMC21) + '. ' + a('Wasm-R3', WASMR3) + '. ' + a('Wasure', WASURE) + '. ' + a('Google Sheets and WasmGC', SHEETS) + '.'),
 ('Small things', a('MicroW8', MICROW8) + '. ' + a('WASM-4', WASM4) + '. ' + a('Sointu', SOINTU) + '. ' + a('demoscene-recomp', RECOMP) + '. ' + a('A Wasm interpreter in a QR code', QRWASM) + '.'),
 ('In bitfilter', a('3.06 containers and microVMs', BF_CONTAINERS) + '. ' + a('4.01 Rust', BF_RUST) + '. ' + a('3.09 languages for machine authors', BF_LANGS) + '. ' + a('6.03 formal methods', BF_FORMAL) + '. ' + a('3.12 TLA+ and seL4', BF_TLA) + '. ' + a('6.11 cybersecurity', BF_SEC) + '. ' + a('5.01 obfuscation', BF_OBFUSC) + '.')])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 7.02, December 24, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Demonstration</dt><dd>scripts/demo87.py. (1) The history of github.com/WebAssembly/proposals ({D['phases']['commits']} commits of README.md and finished-proposals.md, {D['phases']['record_start']} to {D['phases']['record_end']}), parsed for the date each proposal first appeared in each phase. (2) The Community Group's meeting notes in github.com/WebAssembly/meetings (main/2017–2026): meetings with written notes, attendee lists, and every five-point poll recorded as a table of counts ({PO['n']} polls); poll questions were matched from nearby text and checked by hand for those quoted. (3) wasm-feature-detect in Node {D['node']} (V8 {D['v8']}). (4) Measurements: modules written in the text format and assembled with wabt (scripts/demo87_build.mjs), each configuration run in a fresh process (scripts/demo87_run.mjs), bounds-check configurations interleaved, 15 runs each, best and median reported; tiering curves median of 7 processes; machine code from V8's --print-wasm-code. The machine, an {D['cpu']}, was busy with other work throughout, so absolute times are noisy; ratios between configurations run in the same session are the result. Total runtime about three minutes.</dd>
    <dt>Links</dt><dd>DOIs were checked against Crossref, arXiv identifiers against the arXiv API, and every other URL fetched on December 24, 2026 (scripts/demo87_linkcheck.py). Two sources that refuse automated requests are cited through press coverage instead. No exploit code, proof-of-concept repositories or exploitation write-ups are linked; security incidents are cited through vendor advisories and news reports.</dd>
    <dt>Sources</dt><dd>Papers are reported from their abstracts and, for the older ones, from the papers; many 2025–26 items are preprints. Meeting discussions are paraphrased from the public notes, with names as recorded there. A few details are given from the editor's knowledge without a linked source: the browser versions and dates in which the MVP, threads and WasmGC first shipped; PNaCl's shipping history; the Docker founder's 2019 remark about Wasm and WASI; Fastly's per-request instantiation; Rust's WASI target history; and the causes of the slowdowns in Not So Fast as summarized here.</dd>
    <dt>Caveats</dt><dd>Phase dates are when the proposals repository first listed a proposal in a phase, which can lag the vote; the repository begins in October 2018, so transitions from earlier phases are excluded. Poll counts cover only polls recorded as five-point tables; unanimous-consent decisions, which are common, are not counted. Our timings are microbenchmarks of single kernels on one engine and one CPU and should not be read as general overheads.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('7.02', 'December 24, 2026', TITLE, SUBTITLE, DESC, 'WASM|INSIDE', 'A grid of gray squares on a black field, one per byte of a 272-byte WebAssembly module that multiplies matrices, brightness by byte value, read left to right from the magic number at the top left.', body)
os.makedirs(f'{ROOT}/issues/7/articles/02', exist_ok=True)
open(f'{ROOT}/issues/7/articles/02/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
