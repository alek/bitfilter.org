# Settled and open, open problems, assessment, glossary, reading list and colophon of article 7.07, run from gen92.py.

table('Settled and open, December 2026', ['Question', 'State of evidence', 'Main sources'], [
 ['Are CUDA buffer overflows exploitable for code execution?', 'Yes: code injection and Turing-complete ROP shown', a('Guo et al.', GUO24) + ', ' + a('Roels et al.', WOULDA)],
 ['Can a GPU kernel bug reach the host?', 'Yes, through HMM mappings; mitigable cheaply', a('GHost', GHOST)],
 ['Is GDDR6 vulnerable to Rowhammer?', 'Yes, widely, to host root, with ECC (Ampere workstation cards)', a('GDDRHammer', GDDRHAMMER) + ', ' + a('GPUBreach', GPUBREACH) + ', ' + a('GPUThor', GPUTHOR)],
 ['Is HBM on data-center GPUs vulnerable?', 'Not shown in published work; untested is not safe', 'Same papers'],
 ['Does MIG fully isolate tenants?', 'Memory paths yes; last-level TLB was shared', a('TunneLs', TUNNELS)],
 ['Is GPU memory safety affordable in hardware?', 'Prototypes say 1.6–8%', a('CHERI-SIMT', CHERI_SIMT) + ', ' + a('GPUArmor', GPUARMOR)],
 ['Are data-center GPUs exploited in the wild?', 'Not in the KEV catalog; surrounding software is', 'Our KEV analysis; ' + a('Wiz', WIZ_SCAPE)],
 ['Does GPU confidential computing cost much?', 'Under 7% for typical LLM inference on H100', a('Benchmark study', CC_BENCH)],
 ['Will vendors ship kernel-level memory safety?', 'Unknown; research from vendors exists', a('IMT', IMT) + ', ' + a('GPUArmor', GPUARMOR)]])

table('Open problems', ['Problem', 'Status, December 2026', 'Why it matters', 'What a resolution would change'], [
 ['Page-table integrity on GPUs', 'Page tables in attacker-hammerable DRAM', 'Basis of 2026 Rowhammer escalations', 'Rowhammer reduced to data corruption'],
 ['Rowhammer on HBM', 'Untested publicly', 'HBM is where frontier models run', 'Know whether data-center GPUs share the GDDR6 problem'],
 ['Shipping memory safety in GPU hardware', 'Prototypes only', 'Kernels run untrusted inputs', 'Overflows stop being exploitable'],
 ['Complete partitioning', 'TLBs, interconnects, counters leak', 'Multi-tenant GPUs', 'Sharing without side channels'],
 ['Documented ISAs and mitigations', 'SASS and DRAM mitigations undocumented', 'Defenders reverse-engineer too', 'Independent verification'],
 ['Constant-time LLM serving', 'Timing reveals content', 'Every efficient inference trick leaks', 'Efficiency without leakage'],
 ['Driver privilege', 'Large kernel drivers', 'Most exploited GPU layer', 'Bugs contained in user space'],
 ['Evaluation benchmarks', 'GMSBench is new', 'Claims are not comparable', 'Measurable progress']])

essay('Assessment', 'ASSESSMENT', [
 "The request asked whether GPUs are getting the protections CPUs have, or trading security for performance. The evidence of 2024 to 2026 answers both ways. At the boundary, GPUs are catching up quickly: signed and measured firmware, per-context isolation, partitioning, confidential computing that now spans a rack, and standards for device attestation. Inside the kernel, they are where CPUs were before 2000: no non-executable data on NVIDIA's page tables per the published format, no shadow stacks, no tagging, weak randomization, and, until vendors fixed it, memory and registers left over from the previous user. Researchers have shown each of those gaps is exploitable, some to the host.",
 "The trade is real but smaller than it looks. The prototypes put hardware memory safety at 1.6 to 8 percent, the LeftoverLocals fix at a few percent on short kernels and almost nothing on long ones, bounds checks at nothing measurable on memory-bound code in our test, and confidential computing at under 7 percent for typical inference. ECC on GDDR6 costs more, and GPUThor shows it is not enough. The expensive defense is the oldest one, not sharing GPUs between parties who distrust each other, and it is expensive precisely because sharing is how GPU clouds make money.",
 "What attackers exploit today is the software around the GPU: mobile drivers, the browser's GPU process, container toolkits, monitoring agents, inference servers. Defenders should patch and isolate those first, keep untrusted kernels off GPUs that hold valuable data, and use confidential computing where the host is not trusted. The hardware research says the inside of the kernel can be protected cheaply when vendors decide it matters; the history of CPUs says that decision usually follows an incident."])

shout('Closing', 'GUARD|THE KERNEL')

lines('Glossary', [
 ('Kernel (GPU)', 'A function launched on the GPU and run by many threads at once; not the operating-system kernel.'),
 ('Warp, wavefront', 'A group of 32 (NVIDIA) or 32–64 (AMD) threads executing one instruction stream together.'),
 ('Shared / local / threadgroup memory', 'On-chip scratchpad memory shared by a block of threads; CUDA calls it shared memory, OpenCL and Vulkan local memory, Metal threadgroup memory.'),
 ('Local memory (CUDA)', 'Per-thread storage in global memory, holding spills, arrays and the call stack.'),
 ('SASS, PTX', 'NVIDIA\'s undocumented machine code, and the documented virtual instruction set compiled to it.'),
 ('W^X', 'The rule that a page may be writable or executable but not both.'),
 ('Shadow stack', 'A protected second stack holding return addresses, checked on return (Intel CET, Arm GCS).'),
 ('CFI', 'Control-flow integrity: checking that indirect jumps, calls and returns go to legitimate targets.'),
 ('MTE, EMTE', 'Arm\'s Memory Tagging Extension and Apple\'s enhanced variant: tags on memory and pointers checked on access.'),
 ('CHERI', 'A capability architecture in which pointers carry hardware-checked bounds and permissions.'),
 ('ROP', 'Return-oriented programming: chaining existing instruction sequences that end in returns.'),
 ('HMM', 'Heterogeneous Memory Management: Linux support for devices accessing process memory directly.'),
 ('MPS, MIG', 'NVIDIA\'s Multi-Process Service (concurrent kernels from several processes) and Multi-Instance GPU (hardware partitions).'),
 ('Rowhammer', 'Flipping DRAM bits by repeatedly activating neighboring rows.'),
 ('ECC', 'Error-correcting code: extra bits that detect and correct memory errors.'),
 ('Confidential computing', 'Running code in hardware-isolated, encrypted, attested environments that the host cannot read.'),
 ('SPDM, IDE, TDISP', 'Standards for device attestation, PCIe link encryption, and admitting devices into a confidential VM\'s trust boundary.'),
 ('KEV', 'CISA\'s catalog of vulnerabilities known to be exploited in the wild.')])

lines('Reading list', [
 ('The CPU baseline', a('Spectre', SPECTRE) + '. ' + a('Linux shadow stacks', SHSTK) + '. ' + a('Arm GCS', GCS) + '. ' + a('PACMAN', PACMAN) + '. ' + a('TikTag', TIKTAG) + '. ' + a('Apple MIE', APPLE_MIE) + '. ' + a('CHERI ISA', CHERI_ISA) + '. ' + a('0.12', BF_STACK) + '.'),
 ('Kernel memory safety', a('Miele 2015', MIELE) + '. ' + a('GPU memory exploitation for fun and profit', GUO24) + '. ' + a('CUDA, Woulda, Shoulda', WOULDA) + '. ' + a('WarpGuard', WARPGUARD) + '. ' + a('GHost in the Shell', GHOST) + '. ' + a('GMSBench', GMSBENCH) + '.'),
 ('Hardware defenses', a('GPUShield', GPUSHIELD) + '. ' + a('Let-Me-In', LMI) + '. ' + a('GPUArmor', GPUARMOR) + '. ' + a('Implicit Memory Tagging', IMT) + '. ' + a('CHERI-SIMT', CHERI_SIMT) + '. ' + a('CHERI GPU drivers', CHERI_DRIVERS) + '.'),
 ('Leftovers', a('Lee et al. 2014', LEE14) + '. ' + a('LeftoverLocals', LEFTOVER_BLOG) + '. ' + a('Whispering Pixels', WHISPER) + '. ' + a('vLLM CVE-2026-53923', VLLM_CVE) + '.'),
 ('Side channels', a('Rendered Insecure', RENDERED) + '. ' + a('TunneLs', TUNNELS) + '. ' + a('NVBleed', NVBLEED) + '. ' + a('GPU.zip', GPUZIP) + '. ' + a('Hot Pixels', HOTPIXELS) + '. ' + a('Remote timing attacks on LLMs', TIMING_LLM) + '. ' + a('3.02', BF_KVSEC) + '.'),
 ('Rowhammer', a('GPUHammer', GPUHAMMER) + '. ' + a('GDDRHammer', GDDRHAMMER) + '. ' + a('GeForge', GEFORGE) + '. ' + a('GPUBreach', GPUBREACH) + '. ' + a('GPUThor', GPUTHOR) + '.'),
 ('Drivers and toolkits', a('KEV', KEV) + '. ' + a('CVE-2024-0132', WIZ_0132) + '. ' + a('NVIDIAScape', WIZ_SCAPE) + '. ' + a('Open GPU kernel modules', OPEN_KMOD) + '. ' + a('Chrome WebGPU report', WEBGPU_REPORT) + '. ' + a('6.11', BF_CYBER) + '. ' + a('3.06', BF_CONT) + '.'),
 ('Confidential computing', a('Graviton', GRAVITON) + '. ' + a('Telekine', TELEKINE) + '. ' + a('Honeycomb', HONEYCOMB) + '. ' + a('H100 confidential computing', H100_CC) + '. ' + a('Performance study', CC_BENCH) + '. ' + a('A security look at GPU-CC', CC_LOOK) + '.'),
 ('Policy', a('RAND, Securing AI Model Weights', RAND_SL) + '. ' + a('Chip Security Act', CSA_AC) + '. ' + a('Lawfare on chip tracking', LAWFARE_TRACK) + '. ' + a('NVIDIA on backdoors', NV_NOBACKDOOR) + '.'),
 ('Related bitfilter articles', a('2.02 GPU computing', BF_GPUCH) + '. ' + a('3.03 GPU pearls', BF_GPU) + '. ' + a('5.06 accelerators', BF_ACCEL) + '. ' + a('2.10 RDMA', BF_RDMA) + '. ' + a('7.02 WebAssembly', BF_WASM) + '. ' + a('7.06 matrix multiplication', BF_MATMUL) + '. ' + a('2.09 Phrack 73', BF_PHRACK) + '. ' + a('2.01 CPUs', BF_CPU) + '.')])

RUNS = D['runs']
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 7.07, December 26, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Demonstration</dt><dd>scripts/demo92.py, run December 26, 2026. (1) KEV: the copy of CISA's catalog cached for article 6.11 (version {KV['catalog_version']}, {N_KEV:,} entries), searched by keyword and then classified by hand by reading each entry's description; Win32k and GDI entries, CoreGraphics and file-format parsers were excluded as not part of the GPU stack, and the classification is listed in the script. Weakness labels come from each entry's description. (2) NVD: phrase searches of the NVD 2.0 API with exact matching, filtered by vendor name in the description, grouped by our mapping of CWE identifiers; approximate by construction. (3) GPU measurements: torch {T[0]['torch']} with the MPS backend on an Apple M4 (10-core GPU, 24 GB unified memory), custom Metal shaders compiled with torch.mps.compile_shader, best of 15 runs per timing, three trials, load average {LOAD[0]:.0f} to {LOAD[1]:.0f}. Unchecked kernels were given only valid indices and no kernel read memory it had not written; no attack was attempted or reproduced. Figures by scripts/art92.py; numbers in scripts/demo92_out.json.</dd>
    <dt>Links</dt><dd>DOIs were checked against Crossref, arXiv identifiers against the arXiv API, and every other URL fetched on December 26, 2026 (scripts/demo92_linkcheck.py); pages that refuse automated requests were confirmed through Internet Archive snapshots, listed in the script. Claims about papers were checked against their abstracts or full text (scripts/demo92_abs.py, demo92_text.py). Internal links were checked against the titles in scripts/articles.json. No exploit code, proof-of-concept repository or attack procedure is linked or described.</dd>
    <dt>Sources</dt><dd>Paper results are the authors' own; vendor statements (NVIDIA's descriptions of confidential computing and Rubin, Apple's fix for LeftoverLocals as reported by Trail of Bits) are the vendors'. Press reports are cited for NVIDIA's 2025 Rowhammer notice and its 2026 response to GPUThor, because NVIDIA's support pages did not render for automated retrieval, and for the 84 percent attestation figure. A few background facts are given from standard knowledge without a link: the history of stack canaries, NX and ASLR; the dates Linux enabled user shadow stacks (x86, 2023; Arm, 2025); Fermi's introduction of a per-thread call stack in CUDA; the general practice of drivers clearing memory allocated to a new process; the July 2025 US AI action plan's recommendation on location verification; David Reber Jr.'s title at NVIDIA; and Kaspersky's description, in its 37C3 talk, of the undocumented hardware registers used in Operation Triangulation.</dd>
    <dt>Not covered</dt><dd>Physical attacks on GPUs beyond bus snooping, GPU malware and cryptocurrency mining abuse, security of non-GPU AI accelerators (TPUs, NPUs; see 5.06), and the training-side security of models, which 2.09 and 3.02 touch on.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('7.07', 'December 26, 2026', TITLE, SUBTITLE, DESC, 'GPU|SECURITY', "Twenty-four warps of 32 lanes, one row per warp: every lane holds data (a filled cell), but only about one lane in five has a bounds frame drawn around it, and the small hollow mark at the end of each row is a return address with no shadow copy.", body)
os.makedirs(f'{ROOT}/issues/7/articles/07', exist_ok=True)
open(f'{ROOT}/issues/7/articles/07/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
