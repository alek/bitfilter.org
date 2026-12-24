# Note, timeline, numbers, map, part 1 (origins) and part 2 (the specification and its proofs) of article 7.02,
# run from gen87.py. Derived numbers used throughout are computed here.
CENS = {'2018-10-16', '2019-12-06'}     # the repository's first commit, and a commit that renamed every link key
PROPS = [p for p in D['phases']['proposals'] if not p['key'].endswith('.md') and not p['key'].isdigit() and p['key'] not in ('spec', 'mvp')]
def _days(x, y): return (dt.date.fromisoformat(y) - dt.date.fromisoformat(x)).days
TR = {}
for p in PROPS:
    f = {int(k): v for k, v in p['first'].items()}
    for s in (1, 2, 3, 4):
        if s in f and s + 1 in f and f[s] not in CENS and f[s + 1] > f[s]:
            TR.setdefault(s, []).append((_days(f[s], f[s + 1]), p['key']))
def trmed(s): return st.median(x for x, _ in TR[s])
def months(d): return f'{d / 30.44:.0f}'
NOW = {k: sum(1 for p in PROPS if p['now'] == k) for k in (None, 1, 2, 3, 4, 5)}
FULL = sorted((_days(p['first']['1'], p['first']['5']), p['key']) for p in PROPS if '1' in p['first'] and '5' in p['first'] and p['first']['1'] not in CENS)
PO = D['polls']; MT = D['meetings']
B = D['bounds']; CP = D['compile']; TI = D['tiers']; DIS = D['disasm']
def bmin(g, c): return B[g][c]['min']
SCAN_PEN = 100 * (bmin('scan 32 KiB', 'mem32 explicit checks') / bmin('scan 32 KiB', 'mem32 guard regions') - 1)
SCAN64_PEN = 100 * (bmin('scan 32 KiB', 'mem64 guard regions') / bmin('scan 32 KiB', 'mem32 guard regions') - 1)
RAND_SPREAD = max(bmin('random 32 KiB', c) for c in B['random 32 KiB']) / min(bmin('random 32 KiB', c) for c in B['random 32 KiB'])
LIFT = st.median(TI['Liftoff only'][5:]); OPT = st.median(TI['optimizing only'][5:]); DYN = st.median(TI['dynamic tiering (default)'][5:])
MISSING = [k for k, v in D['features']['default'].items() if not v]
NFEAT = len(D['features']['default'])
ATT = {y: MT[y]['median_attendees'] for y in MT if MT[y]['median_attendees']}

essay('A note before we start', 'A NOTE', [
 "WebAssembly turned nine in 2026. It began as a way to run C++ games in a browser tab without plugins; it is now a W3C standard in its third major version, a garbage-collected target for Kotlin, Dart, Java and OCaml, the plug-in format of databases and proxies, the unit of deployment for several edge clouds, a research object with its own mechanized proofs, and a toy that sizecoders squeeze into a few hundred bytes. This article tries to give the view from inside: how the standard is made and argued over, what the engines actually do with it, what the academic literature has measured, and where it falls short.",
 "The sources are of five kinds. <b>The standard's own records</b>: the specification, the proposals repository, and nine years of Community Group meeting notes, which record who argued what and how the room voted. <b>Engine and toolchain writing</b>: the V8, SpiderMonkey, WebKit and Bytecode Alliance blogs, design documents and bug trackers. <b>Research</b>: the PLDI, POPL, OOPSLA, ASPLOS, USENIX and NDSS papers that formalized, broke and measured the format, and the stream of 2025–26 preprints. <b>Community</b>: Hacker News threads, maintainers' blogs and the demoscene. And <b>our own measurements</b>: scripts/demo87.py reads the full history of the proposals repository and every meeting note, extracts every recorded straw poll, and runs small, controlled experiments on V8 14.6 (in Node " + D['node'] + ") to check claims about bounds checks, 64-bit memories and compiler tiers.",
 "<b>A word on \"mailing list conversations\".</b> WebAssembly's arguments mostly happen in GitHub issues and in the meeting notes, which are public and linked here; we quote a few words at most and paraphrase the rest. Earlier bitfilter articles that overlap are linked rather than repeated: " + a('3.06', BF_CONTAINERS) + " on containers and microVMs, " + a('4.01', BF_RUST) + " on Rust, " + a('3.09', BF_LANGS) + " on languages for machine authors, " + a('6.03', BF_FORMAL) + " on formal methods and " + a('6.11', BF_SEC) + " on the state of security. Security material stays at survey level: no exploit code or proof-of-concept repositories are linked."])

lines('WebAssembly in dates', [
 ('2010–13', "Alon Zakai's " + a('Emscripten', EMSCRIPTEN_PAPER) + " compiles C++ to JavaScript; Google ships " + a('Native Client', NACL) + " and then Portable Native Client in Chrome; Mozilla publishes " + a('asm.js', ASMJS) + ", a typed subset of JavaScript that Firefox compiles ahead of time (" + a('Luke Wagner', LUKE_ASMJS) + ")."),
 ('Jun 2015', "The four browser vendors announce WebAssembly together (" + a('Wagner', LUKE_WASM) + ", " + a('Eich', EICH) + ")."),
 ('Mar 2017', "The MVP ships in Firefox and Chrome, then Safari and Edge; " + a('PLDI paper', HAAS) + " by Haas, Rossberg and colleagues. In May Google " + a('retires PNaCl', PNACL_BYE) + "."),
 ('2018', "Conrad Watt's " + a('Isabelle mechanization', WATT_CPP) + " finds soundness bugs in the specification; V8 ships the " + a('Liftoff', LIFTOFF) + " baseline compiler."),
 ('2019', a('WASI', WASI_STD) + " is announced (March); the " + a('Bytecode Alliance', BA_ANNOUNCE) + " forms (November); WebAssembly becomes a " + a('W3C Recommendation', W3C_REC) + " (December)."),
 ('2020–21', a('Not So Fast', NOTSOFAST) + " measures a 45–55 percent gap to native; " + a('Everything Old is New Again', EVERYTHING_OLD) + " shows classic memory bugs are exploitable inside Wasm; Firefox sandboxes libraries with " + a('RLBox', RLBOX_FF95) + "."),
 ('2022–23', "AssemblyScript publishes its " + a('standards objections', AS_OBJ) + "; the CG votes to rebuild exception handling around " + a('exnref', CG_2023_10) + " (24 strongly for, 1 against); garbage collection ships in Chrome and Firefox."),
 ('Jan 2024', a('WASI 0.2', WASI_P2) + " launches the component model era. In March a Wasm type confusion wins " + a('Pwn2Own', PWN2OWN) + " against Chrome."),
 ('2025', "Memory64 ships in Firefox 134 and Chrome 133 (" + a('SpiderMonkey', MEM64_SM) + "); " + a('Wasm 2.0', WASM2) + " and then " + a('Wasm 3.0', WASM3) + " are declared complete (March, September); JSPI ships in Chrome 137; Akamai buys " + a('Fermyon', AKAMAI_FERMYON) + "."),
 ('2026', "Stack switching reaches phase 3 (January); Mozilla asks " + a('why Wasm is a second-class language on the web', MOZ_2026) + " (February); " + a('WASI 0.3', WASI_P3) + " brings native async (June); Apple announces " + a('JSPI for Safari 27', WWDC26) + "; JSPI reaches phase 5 (July); a " + a('recompilation of 1990s demos', RECOMP) + " splits Hacker News (October).")])

table('The demonstration in numbers', ['Measure', 'Value'], [
 ['Commits read from WebAssembly/proposals', f"{D['phases']['commits']} ({D['phases']['record_start']} to {D['phases']['record_end']})"],
 ['Proposals ever tracked there', f"{len(PROPS)}"],
 ['Standardized or finished / in phases 4, 3, 2, 1 / dropped', f"{NOW[5]} / {NOW[4]}, {NOW[3]}, {NOW[2]}, {NOW[1]} / {NOW[None]}"],
 ['Median time from phase 3 to phase 4', f"{months(trmed(3))} months ({len(TR[3])} proposals)"],
 ['Community Group meetings with written notes, 2017–2026', f"{sum(MT[y]['meetings'] for y in MT)}"],
 ['Recorded five-point polls', f"{PO['n']}; {PO['with_against']} drew at least one vote against"],
 ['Proposals detected by wasm-feature-detect in Node ' + D['node'], f"{NFEAT - len(MISSING)} of {NFEAT}"],
 ['Throughput loop: explicit bounds checks versus guard regions', f"+{SCAN_PEN:.0f} percent time"],
 ['Same loop with a 64-bit memory', f"+{SCAN64_PEN:.0f} percent time"],
 ['Optimized versus baseline code, matrix multiply', f"{LIFT / OPT:.1f} times faster"],
 ['Compiling 2,000 functions eagerly: Liftoff / optimizing', f"{CP['eager Liftoff']['compile']:.0f} ms / {CP['eager optimizing']['compile']:.0f} ms"]],
 'From scripts/demo87.py, December 24, 2026, on an ' + D['cpu'] + ' laptop that was busy with other work (load average ' + D['load'].strip('{} ') + '); timings are the best of 15 runs, each configuration in a fresh process. Proposal dates are when the repository first listed a proposal in a phase; the repository starts in October 2018, so earlier history is not in these numbers.')

table('A map of the article', ['Part', 'Question', 'Main sources'], [
 ['1. Origins', 'Why Wasm looks the way it does', 'asm.js, NaCl, the 2017 design'],
 ['2. The specification', 'What the formal semantics buys, and who proved what', 'Isabelle, Coq, Iris, SpecTec'],
 ['3. The process', 'How features are argued into the standard', 'Proposals repo, 111 polls, meeting notes'],
 ['4. Wasm 3.0 and next', 'What was added, what is coming', 'Proposal repos, engine status'],
 ['5. Browser engines', 'Tiers, bounds checks, guard regions', 'V8, SpiderMonkey, JSC; our measurements'],
 ['6. Outside the browser', 'Runtimes, edge, embedded', 'Wasmtime, Cranelift, WAMR, edge platforms'],
 ['7. WASI and components', 'The system interface and its disputes', 'WASI 0.1–0.3, AssemblyScript, WASIX'],
 ['8. Languages', 'Linear-memory and GC toolchains', 'Emscripten, Rust, Kotlin, Dart, OCaml'],
 ['9. Security', 'What the sandbox promises; what broke', 'USENIX, NDSS, S&P, ASPLOS, 2026 preprints'],
 ['10. Performance', 'How fast, measured how', 'Not So Fast, Wasm-R3, Wasure'],
 ['11. Demoscene', 'Sizecoding, intros, recompiled history', 'MicroW8, WASM-4, Sointu'],
 ['12. Critique', 'What is still wrong', 'Mozilla 2026, objections, our data']])

# ---------------------------------------------------------------- Part 1
opener(1, 'Origins', 'ASM|TO|WASM', 'How a typed subset of JavaScript and a failed native sandbox became a portable bytecode, and why the 2017 design made the choices it did.')

essay('asm.js, NaCl and the bargain of 2015', 'BARGAIN', [
 "Two lines of work led to WebAssembly. Google's " + a('Native Client', NACL) + " (2009) ran native x86 code in the browser under software fault isolation, with a validator that checked aligned instruction bundles; its portable successor PNaCl shipped LLVM bitcode and compiled it on the client. It worked, but only in Chrome, and other vendors would not adopt an LLVM-shaped format or the Pepper API that came with it. Mozilla went the other way: " + a('Emscripten', EMSCRIPTEN_PAPER) + " compiled C++ to JavaScript, and " + a('asm.js', ASMJS) + " (2013) defined a strict subset of JavaScript, with integer coercions like <code>x|0</code> as type annotations, that an engine could recognize and compile ahead of time (" + a('Wagner', LUKE_ASMJS) + "). asm.js ran everywhere, slowly where engines did not special-case it, and fast where they did.",
 "The weakness of asm.js was that it was text: large programs meant megabytes of JavaScript to download and parse, and the subset could not grow features like 64-bit integers or threads without contorting JavaScript. In June 2015 the four browser vendors announced a binary format designed jointly (" + a('Wagner', LUKE_WASM) + ", " + a('Eich', EICH) + "): asm.js semantics in a compact, fast-to-validate encoding, with a path to features JavaScript could not express. Google " + a('retired PNaCl', PNACL_BYE) + " two months after the MVP shipped. Lin Clark's " + a('cartoon introduction', CARTOON) + " is still the friendliest account of the period.",
 "The bargain explains much that later looks strange. WebAssembly is not a general virtual machine; it is the smallest thing four rival engine teams could agree to compile with their existing JavaScript backends. That is why the MVP had no garbage collector, no exceptions, no threads, no SIMD and no direct access to the web platform: each would have forced engines to agree on more than they could in 2017. Nine years of proposals since are the slow payment of that debt."])

essay('What the MVP chose', 'MVP', [
 "The MVP's design, documented in the " + a('design repository', DESIGN) + "'s " + a('rationale', DESIGN_RATIONALE) + " and the " + a('PLDI 2017 paper', HAAS) + ", rests on a few decisions. <b>A stack machine with typed locals</b>, so that a module validates in a single linear pass and decodes compactly. <b>Structured control flow only</b>: blocks, loops and ifs with branches to enclosing labels, no arbitrary goto, so that validation is simple and a baseline compiler can generate code in one pass without building a control-flow graph. <b>A linear memory</b>: one contiguous, bounds-checked array of bytes, which C, C++ and Rust map their heaps and stacks onto. <b>No undefined behavior</b>: every instruction has defined results or traps, and the only non-determinism in the MVP is the bit pattern of NaNs and resource exhaustion.",
 "Several choices are about protecting the host rather than the program. Functions are called by index, and indirect calls go through a table with a runtime signature check, so control can only reach function entry points. The call stack is not in linear memory, so return addresses cannot be overwritten. Code is not addressable data, so there is no self-modifying code. These properties are why Wasm makes a good sandbox; Part 9 explains why they do little for the program being sandboxed.",
 "The less discussed decision is that the binary format was designed for <b>streaming compilation</b>: the code section can be compiled function by function while bytes arrive, and function bodies are self-delimiting so that several threads can compile in parallel. Engines exploited this immediately (Firefox's " + a('streaming and tiering compiler', SM_STREAMING) + " of 2018 compiled faster than the network delivered), and it is why baseline compilers matter so much more for Wasm than for most JITs: a 30-megabyte game should be running before it has finished downloading."])

table('Design decisions of 2017 and why', ['Decision', 'Reason given', 'Later consequence'], [
 ['Stack machine, typed locals', 'Compact encoding; one-pass validation', 'Easy single-pass compilers (Liftoff, Winch); awkward multi-value until 2.0'],
 ['Structured control flow', 'Simple validation; no CFG needed to compile', 'Compilers must restructure arbitrary control flow (the Relooper)'],
 ['Linear memory of 32-bit addresses', 'Maps C heaps; guard regions remove bounds checks', 'Memory64 is slower (Part 5)'],
 ['Call stack outside linear memory', 'Protects return addresses', 'Stack switching and GC stack scanning need new features'],
 ['Tables and checked indirect calls', 'Coarse control-flow integrity', 'Function pointers in C become table indices'],
 ['No undefined behavior', 'Portability; formal semantics', 'Relaxed SIMD had to add bounded non-determinism back'],
 ['Imports and exports only', 'Embedder decides capabilities', 'All web API access goes through JavaScript glue'],
 ['Binary format with sections', 'Streaming and parallel compilation', 'Custom sections carry names, DWARF, metadata']],
 'From the design rationale, the PLDI 2017 paper and the proposals that later revisited each decision.')

essay('Structured control flow and the Relooper', 'RELOOP', [
 "Of the MVP's decisions, structured control flow drew the most criticism, and the argument has never fully ended. LLVM and GCC produce arbitrary control-flow graphs, including irreducible ones (loops with several entries); Wasm only accepts nested blocks and loops. Emscripten inherited from its asm.js days an algorithm called the Relooper, which reconstructs structured control flow from a graph, inserting a helper variable and a dispatch switch when the graph is irreducible; Binaryen's " + a('implementation', STACKIFY) + " is still in use, and LLVM's backend has its own \"CFG stackifier\". Norman Ramsey's " + a('Beyond Relooper', RELOOPER_RAMSEY) + " (ICFP 2022) recast the problem as a recursive translation driven by the dominator tree, showing that reducible graphs need no helper variables at all, and that the difficulty was always irreducibility, not structure.",
 "Engine developers defend the choice on two grounds: it makes validation and one-pass compilation trivial, and in practice irreducible control flow is rare in compiled code (it mostly arises from hand-written state machines and some optimizations, such as jump threading, which toolchains can tune). Language implementers who compile interpreters or coroutines to Wasm feel the cost more, because their natural output is a large switch in a loop. A phase-1 proposal called funclets, which would have added arbitrary control flow, appears in the proposals history in late 2018 and was dropped; " + a('relaxed dead code validation', RDCV) + ", in phase 2, tidies a related corner of the type system that toolchains trip over.",
 "The deeper lesson is that the shape of the bytecode determined the shape of everything downstream. Every Wasm engine can compile in one pass because no engine has to rebuild a control-flow graph to understand the code; every Wasm compiler has to do the restructuring work instead. That trade, made in 2016 to keep four engine teams on board, is visible in every part of this article."])

# ---------------------------------------------------------------- Part 2
opener(2, 'The specification and its proofs', 'SPEC|AND|PROOF', 'A mainstream standard with a formal semantics, a reference interpreter and machine-checked proofs, and what that has bought.')

essay('A standard with a formal semantics', 'FORMAL', [
 "WebAssembly is unusual among industrial standards: its " + a('specification', SPEC) + " defines validation as a type system and execution as a small-step operational semantics, written as inference rules, with the prose as a reading of the rules rather than the other way round. Andreas Rossberg, the specification's long-time editor, also maintains an OCaml " + a('reference interpreter', REFINTERP) + " that executes the spec's test suite, and every new feature must arrive with formal rules, prose, an interpreter implementation and tests before it can be standardized.",
 "This was tested almost at once. Conrad Watt's " + a('Isabelle/HOL mechanization', WATT_CPP) + " (CPP 2018) proved the type system sound and, in doing so, found errors in the official specification, which were fixed before the W3C Recommendation; he also produced a verified executable interpreter and type checker. Watt and colleagues later produced " + a('two mechanizations of Wasm 1.0', TWO_MECH) + ", in Isabelle and in Coq (the Coq one now " + a('WasmCert-Coq', WASMCERT) + "), and " + a('Iris-Wasm', IRISWASM) + " (PLDI 2023) built a separation logic on top, for proving that modules respect each other's encapsulation even when linked with untrusted code. Watt's PhD also produced " + a('a program logic for encapsulated Wasm', WASMLOGIC) + " and the " + a('CT-Wasm', CTWASM) + " extension for constant-time cryptography, which typed secret values so that the validator rejects secret-dependent branches and memory accesses.",
 "The 2025–26 literature continues the line: " + a('Iris-WasmFX', IRISFX) + " (PLDI 2026) extends the logic to the stack-switching proposal before it ships, " + a('Proteus', PROTEUS) + " is an interval analyzer proved sound in Lean 4 against its own control-flow graph, " + a('Wanilla', WANILLA) + " gives a sound static non-interference analysis, and " + a('CHC-based verification', CHC) + " encodes Wasm programs as constrained Horn clauses. bitfilter's " + a('6.03', BF_FORMAL) + " surveys the wider landscape of formal methods these belong to."])

table('Mechanizations and verified tools', ['Work', 'Year', 'Prover', 'What it established'], [
 [a('Watt, CPP', WATT_CPP), '2018', 'Isabelle/HOL', 'Type soundness of Wasm 1.0; found and fixed spec errors; verified interpreter'],
 [a('CT-Wasm', CTWASM), '2019', 'Isabelle', 'Typed constant-time cryptography; information-flow soundness'],
 [a('Weakening WebAssembly', WEAKENING), '2019', 'Isabelle (model)', 'Relaxed memory model for shared memories, compatible with JavaScript\'s'],
 [a('Two mechanizations', TWO_MECH), '2021', 'Isabelle and Coq', 'Wasm 1.0 in two provers; became WasmCert'],
 [a('Iris-Wasm', IRISWASM), '2023', 'Coq/Iris', 'Separation logic; robust safety against unknown modules'],
 [a('SpecTec', SPECTEC), '2024', 'DSL with backends', 'One source for the spec\'s formal rules, prose and prover definitions'],
 [a('Crocus', CROCUS), '2024', 'SMT', 'Verified Cranelift instruction-selection rules; found two new bugs'],
 [a('Iris-WasmFX', IRISFX), '2026', 'Coq/Iris', 'Program logic for effect handlers (stack switching)'],
 [a('Proteus', PROTEUS), '2026', 'Lean 4', 'Interval analyzer proved sound against its control-flow graph']],
 'A selection. Crocus is discussed with Wasmtime in Part 6 and with verified compilers in Part 9.')

essay('SpecTec, profiles and the memory model', 'SPECTEC', [
 "By 2022 the specification had a practical problem: every feature had to be written four times (formal rules in LaTeX, prose pseudocode, the reference interpreter, and whatever theorem-prover definitions researchers maintained), and the copies drifted. The answer is " + a('SpecTec', SPECTEC) + " (" + a('preprint', SPECTEC_AX) + "), a domain-specific language in which the rules are written once, from which the formal notation, the prose and prover definitions are generated. The CG discussed it at its October 2023 in-person meeting (" + a('notes', CG_2023_10) + ") and adopted it; Wasm 3.0 is, in the announcement's words, the first version produced with the new toolchain (" + a('Rossberg', WASM3) + "). It is rare for a standards body to rebuild its document pipeline around a research artifact, and it is one reason Wasm's spec keeps a formal core while growing.",
 "Two semantic questions shaped Wasm 3.0. The first was <b>determinism</b>. Relaxed SIMD lets instructions such as fused multiply-add or out-of-range lane swizzles return implementation-specific results from a fixed set, which breaks the MVP's promise that a module computes the same thing everywhere. The CG answered with " + a('profiles', PROFILES) + ": at the same 2023 meeting it voted to add a deterministic profile that fixes those results (12 strongly for, 18 for, 11 neutral, none against), and Wasm 3.0 ships it for blockchains and replay systems (" + a('notes', CG_2023_10) + ", " + a('Wasm 3.0', WASM3) + ").",
 "The second was <b>shared memory</b>. Threads in Wasm are web workers sharing a memory, so the memory model had to agree with JavaScript's for SharedArrayBuffer. " + a('Weakening WebAssembly', WEAKENING) + " (OOPSLA 2019) formalized an axiomatic model compatible with JavaScript's and found that JavaScript's own model needed repairs. The threads proposal has been in phase 4 since October 2023, held back by its interaction with profiles and the web's cross-origin isolation rules; in 2026 the CG was voting on " + a('acquire-release atomics', CG_2026_09_22) + " and debating relaxed atomics, the next layer down the C++ memory model."])
