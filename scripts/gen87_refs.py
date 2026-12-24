# References for article 7.02 (WebAssembly from the inside), run from gen87.py via exec().
# arXiv identifiers were checked against the arXiv API, DOIs against Crossref (scripts/demo87_crossref.py), and every
# other URL was fetched on December 24, 2026 (scripts/demo87_linkcheck.py).
TITLE = 'WebAssembly from the inside, 2026: the spec and its proofs, the proposal process and its polls, Wasm 3.0, engine internals, WASI 0.3 and components, the security and performance research, and the demoscene'
SUBTITLE = 'An insider\'s survey of the format nine years after its first release: how the standard is made and argued over, what Wasm 3.0 added and what is next, how V8, SpiderMonkey, JavaScriptCore and Wasmtime compile it, what the component model is for and who objects, what the academic literature has found about its security and speed, and what people make with it in four kilobytes'
DESC = 'Article 7.02 of bitfilter: WebAssembly in depth at the end of 2026. History (asm.js, NaCl and PNaCl, the 2017 MVP, structured control flow and the Relooper); the formal specification and its mechanizations (Isabelle, WasmCert-Coq, Iris-Wasm, SpecTec, the relaxed memory model); the Community Group process read from its records (phase timelines of every proposal since 2018, 111 recorded straw polls, meeting attendance); Wasm 2.0 and 3.0 (GC, typed references, tail calls, exnref exception handling, memory64, multi-memory, relaxed SIMD, the deterministic profile, JS string builtins, branch hinting) and the pipeline (JSPI, threads, stack switching and WasmFX, custom descriptors, custom page sizes, wide arithmetic, compact imports, ESM integration, shared-everything threads); engine internals (V8 Liftoff, Turbofan and Turboshaft, dynamic tiering, lazy compilation, deopts; SpiderMonkey; JavaScriptCore IPInt, BBQ and OMG; guard regions and bounds checks); Wasmtime, Cranelift, ISLE, e-graphs, Winch and Pulley, WAMR, wasm3, Wizer, WasmEdge, Wasmer and WASIX, edge platforms; WASI 0.1, 0.2 and 0.3 and the component model, with the AssemblyScript and WASIX disputes; toolchains from Emscripten and Binaryen to Kotlin, Dart, Java, OCaml, Scheme, Swift and Python; security research (binary security, Spectre and Swivel, RLBox, VeriWasm, vWasm, Crocus, fuzzing, engine bugs, obfuscation); performance research (Not So Fast, Wasm-R3, Wasure); demoscene and sizecoding (MicroW8, WASM-4, Sointu, demoscene-recomp); and measurements in V8 14.6 of bounds checks, memory64, compiler tiers and lazy compilation.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'
def GH(p): return f'https://github.com/{p}'
def MEET(p): return f'https://github.com/WebAssembly/meetings/blob/main/main/{p}'

# bitfilter
BF_CONTAINERS = '/issues/3/articles/06/'; BF_RUST = '/issues/4/articles/01/'; BF_GPU = '/issues/3/articles/03/'
BF_LANGS = '/issues/3/articles/09/'; BF_SEC = '/issues/6/articles/11/'; BF_FORMAL = '/issues/6/articles/03/'
BF_TLA = '/issues/3/articles/12/'; BF_ZINES = '/issues/5/articles/03/'; BF_PHRACK = '/issues/2/articles/09/'
BF_SRE = '/issues/5/articles/05/'; BF_SEARCH = '/issues/5/articles/11/'; BF_CODEVIZ = '/issues/3/articles/10/'
BF_OBFUSC = '/issues/5/articles/01/'

# Origins
ASMJS = 'https://en.wikipedia.org/wiki/Asm.js'
LUKE_ASMJS = 'https://blog.mozilla.org/luke/2013/03/21/asm-js-in-firefox-nightly/'
LUKE_WASM = 'https://blog.mozilla.org/luke/2015/06/17/webassembly/'
EICH = 'https://brendaneich.com/2015/06/from-asm-js-to-webassembly/'
EMSCRIPTEN_PAPER = DOI('10.1145/2048147.2048224')
NACL = DOI('10.1109/SP.2009.25')
PNACL_BYE = 'https://blog.chromium.org/2017/05/goodbye-pnacl-hello-webassembly.html'
CARTOON = 'https://hacks.mozilla.org/2017/02/a-cartoon-intro-to-webassembly/'
HAAS = DOI('10.1145/3062341.3062363')
CACM = DOI('10.1145/3282510')
W3C_REC = 'https://www.w3.org/press-releases/2019/wasm/'
DESIGN = GH('WebAssembly/design')
DESIGN_RATIONALE = 'https://github.com/WebAssembly/design/blob/main/Rationale.md'
RELOOPER_RAMSEY = DOI('10.1145/3547621')
STACKIFY = 'https://github.com/WebAssembly/binaryen/blob/main/src/cfg/Relooper.h'
WASM2 = 'https://webassembly.org/news/2025-03-20-wasm-2.0/'
WASM3 = 'https://webassembly.org/news/2025-09-17-wasm-3.0/'
WASM3_HN = 'https://news.ycombinator.com/item?id=45279384'
FEATURES = 'https://webassembly.org/features/'
SPEC = 'https://webassembly.github.io/spec/'
SPEC_REPO = GH('WebAssembly/spec')
REFINTERP = 'https://github.com/WebAssembly/spec/tree/main/interpreter'

# Formal
WATT_CPP = DOI('10.1145/3167082')
TWO_MECH = DOI('10.1007/978-3-030-90870-6_4')
WASMCERT = GH('WasmCert/WasmCert-Coq')
IRISWASM = DOI('10.1145/3591265')
IRISFX = 'https://cs.au.dk/~birke/papers/2026-pldi-iris-wasmfx.pdf'
SPECTEC = DOI('10.1145/3656440')
SPECTEC_AX = AX('2311.07223')
WEAKENING = DOI('10.1145/3360559')
CTWASM = AX('1808.01348')
WASMLOGIC = AX('1811.03479')
PROTEUS = AX('2612.13519')
WANILLA = AX('2509.08758')
CHC = AX('2607.17220')

# Process
PROPOSALS = GH('WebAssembly/proposals')
FINISHED = 'https://github.com/WebAssembly/proposals/blob/main/finished-proposals.md'
PHASES = 'https://github.com/WebAssembly/meetings/blob/main/process/phases.md'
MEETINGS = GH('WebAssembly/meetings')
CG_PAGE = 'https://www.w3.org/groups/cg/webassembly/'
CG_2023_10 = MEET('2023/CG-10.md')
CG_2020_04_28 = MEET('2020/CG-04-28.md')
CG_2017_07 = MEET('2017/CG-07.md')
CG_2018_TPAC = MEET('2018/TPAC.md')
CG_2024_06 = MEET('2024/CG-06.md')
CG_2026_06_30 = MEET('2026/CG-2026-06-30.md')
CG_2026_09_22 = MEET('2026/CG-2026-09-22.md')
CG_2026_03_10 = MEET('2026/CG-2026-03-10.md')
WG_2025_07_23 = MEET('2025/WG-07-23.md')
WG_2024_07_10 = MEET('2024/WG-07-10.md')
EH_281 = 'https://github.com/WebAssembly/exception-handling/issues/281'
STRINGREF_REQUIEM = 'https://wingolog.org/archives/2023/10/19/requiem-for-a-stringref'
STRINGREF = GH('WebAssembly/stringref')
JSSTRING = GH('WebAssembly/js-string-builtins')
JSSTRING_MDN = 'https://developer.mozilla.org/en-US/docs/WebAssembly/JavaScript_builtins'
TAG_940 = 'https://github.com/w3ctag/design-reviews/issues/940'
AS_OBJ = 'https://assemblyscript.org/standards-objections.html'
AS_DEVCLASS = 'https://devclass.com/2022/09/08/assemblyscript-project-wasi-damages-open-standards-and-the-web/'
IT_13 = 'https://github.com/WebAssembly/interface-types/issues/13'
WASIX_IW = 'https://www.infoworld.com/article/3700569/wasix-undermines-webassembly-system-interface-spec-bytecode-alliance-says.html'
BA_ANNOUNCE = 'https://hacks.mozilla.org/2019/11/announcing-the-bytecode-alliance/'

# Features and proposals
GC_REPO = GH('WebAssembly/gc'); FUNCREF = GH('WebAssembly/function-references'); TAILCALL = GH('WebAssembly/tail-call')
EH_REPO = GH('WebAssembly/exception-handling'); MEM64 = GH('WebAssembly/memory64'); MULTIMEM = GH('WebAssembly/multi-memory')
RELAXED = GH('WebAssembly/relaxed-simd'); BRANCHHINT = GH('WebAssembly/branch-hinting'); ANNOT = GH('WebAssembly/annotations')
THREADS = GH('WebAssembly/threads'); JSPI = GH('WebAssembly/js-promise-integration'); STACKSW = GH('WebAssembly/stack-switching')
CUSTDESC = GH('WebAssembly/custom-descriptors'); CPS = GH('WebAssembly/custom-page-sizes'); WIDE = GH('WebAssembly/wide-arithmetic')
COMPACT = GH('WebAssembly/compact-import-section'); ESM = GH('WebAssembly/esm-integration'); SET = GH('WebAssembly/shared-everything-threads')
FP16 = GH('WebAssembly/half-precision'); PROFILES = GH('WebAssembly/profiles'); RDCV = GH('WebAssembly/relaxed-dead-code-validation')
WASMFX = AX('2308.08347'); STACKSW_EVAL = AX('2612.03634')
MEM64_SM = 'https://spidermonkey.dev/blog/2025/01/15/is-memory64-actually-worth-using.html'
JSPI_NEWAPI = 'https://v8.dev/blog/jspi-newapi'
JSPI_CANIUSE = 'https://caniuse.com/wf-wasm-jspi'
WASMFXTIME = GH('wasmfx/wasmfxtime')

# Engines
LIFTOFF = 'https://v8.dev/blog/liftoff'
V8_PIPELINE = 'https://v8.dev/docs/wasm-compilation-pipeline'
V8_TIERING = 'https://v8.dev/blog/wasm-dynamic-tiering'
V8_CACHE = 'https://v8.dev/blog/wasm-code-caching'
V8_SPEC = 'https://v8.dev/blog/wasm-speculative-optimizations'
V8_GCPORT = 'https://v8.dev/blog/wasm-gc-porting'
V8_TAIL = 'https://v8.dev/blog/wasm-tail-call'
V8_SON = 'https://v8.dev/blog/leaving-the-sea-of-nodes'
V8_SANDBOX = 'https://v8.dev/blog/sandbox'
V8_SPECTER = 'https://v8.dev/blog/spectre'
V8_DRUMBRAKE = 'https://groups.google.com/a/chromium.org/g/chromium-dev/c/HDVGsHrhWCY'
SM_STREAMING = 'https://hacks.mozilla.org/2018/01/making-webassembly-even-faster-firefoxs-new-streaming-and-tiering-compiler/'
MOZ_2026 = 'https://hacks.mozilla.org/2026/02/making-webassembly-a-first-class-language-on-the-web/'
JSC_2017 = 'https://webkit.org/blog/7691/webassembly/'
JSC_IPINT = 'https://bugs.webkit.org/show_bug.cgi?id=258950'
JSC_IPINT_ON = 'https://bugs.webkit.org/show_bug.cgi?id=285025'
INPLACE = AX('2205.01183')
BASELINE = AX('2305.13241')
WIZARD = GH('titzer/wizard-engine')
WHAMM = AX('2504.20192')
STP251 = 'https://developer.apple.com/documentation/safari-technology-preview-release-notes/stp-release-251'

# Runtimes
WASMTIME = 'https://wasmtime.dev/'
WT_PROPOSALS = 'https://docs.wasmtime.dev/stability-wasm-proposals.html'
WT_SECURITY = 'https://bytecodealliance.org/articles/security-and-correctness-in-wasmtime'
WT_PULLEY = 'https://docs.wasmtime.dev/examples-pulley.html'
WT_WINCH = 'https://bytecodealliance.org/articles/winch-aarch64-support'
ISLE = 'https://cfallin.org/blog/2023/01/20/cranelift-isle/'
EGRAPH_RFC = 'https://github.com/bytecodealliance/rfcs/blob/main/accepted/cranelift-egraph.md'
CROCUS = DOI('10.1145/3617232.3624862')
WT_CVE = 'https://github.com/bytecodealliance/wasmtime/security/advisories/GHSA-ff4p-7xrq-q5r8'
WAMR = GH('bytecodealliance/wasm-micro-runtime')
WASM3RT = GH('wasm3/wasm3')
WIZER = GH('bytecodealliance/wizer')
WASMEDGE = 'https://wasmedge.org/'
WASMER = 'https://wasmer.io/'
CF_ISOLATES = 'https://blog.cloudflare.com/cloud-computing-without-containers/'
AKAMAI_FERMYON = 'https://siliconangle.com/2025/12/01/akamai-acquires-webassembly-function-service-startup-fermyon/'
SPIN = GH('spinframework/spin')
RUNWASI = GH('containerd/runwasi')
DOCKER_WASM = 'https://www.docker.com/blog/docker-wasm-technical-preview/'
PROXYWASM = GH('proxy-wasm/spec')
EXTISM = 'https://extism.org/'
WALI = AX('2312.03858')
ARINC = AX('2611.00891')
TREVM = AX('2604.27570')
CHECKPOINT = AX('2611.27225')
COLDSTART = AX('2611.12620')
RESISO = AX('2509.11242')
LUMOS = AX('2510.05118')
UNIKERNEL = AX('2509.09400')

# WASI and components
WASI_STD = 'https://hacks.mozilla.org/2019/03/standardizing-wasi-a-webassembly-system-interface/'
WASI_RELEASES = 'https://wasi.dev/releases'
WASI_P3 = 'https://wasi.dev/releases/wasi-p3'
WASI_P2 = 'https://bytecodealliance.org/articles/WASI-0.2'
CM_DOCS = 'https://component-model.bytecodealliance.org/'
CM_FAQ = 'https://component-model.bytecodealliance.org/reference/faq.html'
CM_REPO = GH('WebAssembly/component-model')
JCO = GH('bytecodealliance/jco')
WITBINDGEN = GH('bytecodealliance/wit-bindgen')
LIQUIDWASM = AX('2612.13498')
WASMLENS = AX('2611.12710')
AWS_COMP = AX('2611.11293')
INSTRUMENT = AX('2610.38682')
EPICO = AX('2608.02361')
MCPSAND = AX('2601.01241')

# Languages and toolchains
EMSCRIPTEN = 'https://emscripten.org/'
BINARYEN = GH('WebAssembly/binaryen')
ASYNCIFY = 'https://kripken.github.io/blog/wasm/2019/07/16/asyncify.html'
RUST_WASI = 'https://blog.rust-lang.org/2024/04/09/updates-to-rusts-wasi-targets.html'
RUSTWASM_SUNSET = 'https://blog.rust-lang.org/inside-rust/2025/07/21/sunsetting-the-rustwasm-github-org/'
GO_WASI = 'https://go.dev/blog/wasi'
GO_EXPORT = 'https://go.dev/blog/wasmexport'
TINYGO = 'https://tinygo.org/'
KOTLIN = 'https://kotlinlang.org/docs/wasm-overview.html'
FLUTTER = 'https://docs.flutter.dev/platform-integration/web/wasm'
SHEETS = 'https://web.dev/case-studies/google-sheets-wasmgc'
J2CL = GH('google/j2cl')
WASM_OF_OCAML = GH('ocsigen/js_of_ocaml')
HOOT = 'https://spritely.institute/hoot/'
SWIFT = 'https://swift.org/documentation/articles/wasm-getting-started.html'
PYODIDE = 'https://pyodide.org/'
PEP11 = 'https://peps.python.org/pep-0011/'
BLAZOR = 'https://learn.microsoft.com/en-us/aspnet/core/blazor/'
ASSEMBLYSCRIPT = 'https://www.assemblyscript.org/'
WAMI = AX('2506.16048')
WALLE = AX('2606.21919')
WP_PLAYGROUND = 'https://wordpress.github.io/wordpress-playground/'
SQLITE = 'https://sqlite.org/wasm'
DUCKDB = 'https://duckdb.org/2021/10/29/duckdb-wasm.html'
V86 = GH('copy/v86')
FIGMA = 'https://www.figma.com/blog/webassembly-cut-figmas-load-time-by-3x/'
PHOTOSHOP = 'https://web.dev/articles/ps-on-the-web'
DEBUG_2020 = 'https://developer.chrome.com/blog/wasm-debugging-2020'

# Security
EVERYTHING_OLD = 'https://www.usenix.org/conference/usenixsecurity20/presentation/lehmann'
RLBOX = 'https://www.usenix.org/conference/usenixsecurity20/presentation/narayan'
RLBOX_FF95 = 'https://hacks.mozilla.org/2021/12/webassembly-and-back-again-fine-grained-sandboxing-in-firefox-95/'
SWIVEL = AX('2102.12730')
VERIWASM = GH('PLSysSec/veriwasm')
VWASM = 'https://www.usenix.org/conference/usenixsecurity22/presentation/bosamiya'
MSWASM = AX('1910.09586')
CAGE = AX('2408.11456')
SSP = AX('2410.17925')
WALMA = AX('2603.24167')
WEBVULNS = AX('2603.09426')
RUNTIME_BUGS = AX('2301.12102')
WRTESTER = AX('2312.10456')
WEAVER = AX('2603.18789')
NEWKID = DOI('10.1007/978-3-030-22038-9_2')
REALWORLD = DOI('10.1145/3442381.3450138')
WOBFUSCATOR = DOI('10.1109/SP46214.2022.9833626')
ANDROWASM = AX('2602.18082')
FINGERPRINT = AX('2508.21219')
SEVSNP = AX('2512.14376')
NOTDEC = AX('2608.03286')
LLMDEC = AX('2612.26703')
SOK_ANALYSIS = AX('2401.05943')
SEC_REVIEW = AX('2407.12297')
PWN2OWN = 'https://www.bleepingcomputer.com/news/security/google-fixes-chrome-zero-days-exploited-at-pwn2own-2024/'
CONCOLIC = AX('2608.18327')
WASMMEND = AX('2608.05521')
INDUSTRY = AX('2503.21240')

# Performance
NOTSOFAST = 'https://www.usenix.org/conference/atc19/presentation/jangda'
NOTSOFAST_AX = AX('1901.09056')
IMC21 = DOI('10.1145/3487552.3487827')
WASMR3 = AX('2409.00708')
WASURE = AX('2602.05488')
WARPL = AX('2604.13693')
SQLWASM = AX('2104.15098')

# Demoscene and creative
MICROW8 = GH('exoticorn/microw8')
WASM4 = 'https://wasm4.org/'
WASM4_JAM = 'https://itch.io/jam/wasm4-v2'
SOINTU = GH('vsariola/sointu')
RECOMP = 'https://treylorswift.github.io/demoscene-recomp/web/'
RECOMP_HN = 'https://news.ycombinator.com/item?id=50002426'
QRWASM = 'https://purplesyringa.moe/blog/this-wasm-interpreter-fits-in-a-qr-code'
REVISION = 'https://2026.revision-party.net/'
REVISION_ARCHIVE = 'https://archive.revision-party.net/2025/'
SCENEORG = 'https://files.scene.org/'
POUET = 'https://www.pouet.net/'
INCENDIUM = 'https://ylilammi-website.pages.dev/posts/2025-04-01-incendium'
WWDC26 = 'https://webkit.org/blog/17967/news-from-wwdc26-webkit-in-safari-27-beta/'
FINISHED_LIST = FINISHED
REDMONK = 'https://redmonk.com/kholterhoff/?p=400'
