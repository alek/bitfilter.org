# Numbers, note, timeline, part 1 (the CPU baseline) and part 2 (the GPU model) of article 7.07, run from gen92.py.
KV = D['kev']; KROWS = KV['rows']; N_GPU = len(KROWS); N_KEV = KV['total']
LAY = KV['by_layer']; WK = KV['by_weakness']
MOB = LAY['Mobile GPU kernel drivers']; BRW = LAY['Browser GPU and graphics stack']; WIN = LAY['Windows graphics kernel and compositor']
MALI = sum(1 for r in KROWS if r['vendor'] == 'Arm' or (r['vendor'] == 'Samsung'))
QC = sum(1 for r in KROWS if r['vendor'] == 'Qualcomm'); APL = sum(1 for r in KROWS if r['vendor'] == 'Apple')
NV = D['nvd']
def nvd(p, y=None): return NV[p]['n'] if y is None else NV[p]['years'].get(str(y), 0)
MEMGROUPS = {'out-of-bounds write', 'out-of-bounds read', 'memory bounds (generic)', 'improper index validation', 'use after free',
             'null dereference', 'integer overflow', 'untrusted pointer dereference', 'uninitialized resource'}
def memshare(p):
    g = dict(NV[p]['groups']); return sum(v for k, v in g.items() if k in MEMGROUPS)
T = D['mps_trials']
def rng(f):
    v = [f(t) for t in T]; return min(v), max(v)
def pct(x): return f'{(x - 1) * 100:+.0f}%'
def _p(x):
    v = round((x - 1) * 100); return '0%' if v == 0 else f'{v:+d}%'.replace('-', '−')
def prng(f):
    lo, hi = rng(f); a_, b_ = _p(lo), _p(hi)
    return a_ if a_ == b_ else f'{a_} to {b_}'
ZF = [t['zero_fill'][-1] for t in T]
ZGB = st.median(z['zero_GBps'] for z in ZF); ZMS = st.median(z['zero_s'] for z in ZF) * 1000
RWGB = st.median(z['rw_GBps'] for z in ZF)
TG = lambda k: (lambda t: t['threadgroup'][k]['tg_zero'] / t['threadgroup'][k]['tg_raw'])
GA = lambda k: (lambda t: t['gather'][k]['gather_chk'] / t['gather'][k]['gather_raw'])
GC = lambda k: (lambda t: t['gather'][k]['gather_clamp'] / t['gather'][k]['gather_raw'])
CH = lambda k: (lambda t: t['chase'][k]['chase_chk'] / t['chase'][k]['chase_raw'])
LOAD = (min(t['load_start'] for t in T), max(t['load_end'] for t in T))

essay('A note before we start', 'A NOTE', [
 "A modern CPU defends a running program with a stack of mechanisms accumulated over thirty years of exploitation: pages that cannot be both written and executed, randomized address layouts, canaries on the stack, hardware shadow stacks that keep a second copy of every return address, tagged memory, pointer signatures, privilege rings that keep the kernel from touching user pages, an IOMMU that keeps devices from touching the wrong memory, and enclaves and confidential virtual machines for code that does not trust the operating system. Each was a response to a class of attack, and each costs something.",
 "A GPU in 2026 runs most of the world's AI computation, holds model weights and prompts in plaintext, and is increasingly shared between tenants. The question this article asks is the one in its request: are GPUs getting the same protections, or is security being traded for throughput? The short answer is that the boundary around the GPU has been hardened, with signed firmware, per-context page tables, an IOMMU on the host side, partitioning and, since Hopper, confidential computing, while the inside of a GPU kernel runs with roughly the protections a CPU program had in 1995. The research of 2024 to 2026 has been about what that gap allows, and how cheaply it could be closed.",
 "The article is a defender's survey. It describes attacks at the level of what was found, on which hardware, and what was fixed; it links papers, advisories and vendor posts, never exploit code. Numbers are the authors' own unless marked as ours. The demonstration on an Apple M4 measures the cost of three defenses and analyzes public vulnerability data; it attempts no attack."])

table('A timeline of GPU security, 2014–2026', ['When', 'Event', 'Source'], [
 ['2014', 'Residual GPU memory leaks rendered web pages across processes', a('Lee et al., S&P', LEE14)],
 ['2015', 'First analysis of buffer overflows in CUDA', a('Miele', MIELE)],
 ['2017–2018', 'Covert and side channels between co-resident GPU kernels; GPU used to speed up Rowhammer from a browser', a('MICRO', COVERT17) + ', ' + a('CCS', RENDERED) + ', ' + a('Grand Pwning Unit', GPWN)],
 ['2018–2020', 'Research GPU enclaves: Graviton, HIX, Telekine', a('OSDI', GRAVITON) + ', ' + a('ASPLOS', HIX) + ', ' + a('NSDI', TELEKINE)],
 ['2020', 'Microsoft disables, then removes, Hyper-V RemoteFX vGPU over security flaws', a('KB4570006', REMOTEFX)],
 ['2021–2025', 'Arm Mali, Qualcomm Adreno and Apple GPU driver bugs exploited in the wild', a('CISA KEV', KEV)],
 ['2022–2023', 'NVIDIA H100 ships GPU confidential computing; MIG\'s shared TLB shown to leak', a('NVIDIA', H100_CC) + ', ' + a('TunneLs', TUNNELS)],
 ['January 2024', 'LeftoverLocals: local memory not cleared on Apple, AMD, Qualcomm and Imagination GPUs', a('Trail of Bits', LEFTOVER_BLOG)],
 ['2024', 'Code injection and return-oriented programming shown inside CUDA kernels; container-toolkit escape', a('Guo et al.', GUO24) + ', ' + a('Wiz', WIZ_0132)],
 ['July 2025', 'GPUHammer: first Rowhammer bit flips in a discrete GPU; NVIDIA advises ECC; NVIDIAScape', a('USENIX', GPUHAMMER) + ', ' + a('Wiz', WIZ_SCAPE)],
 ['2026', 'GDDRHammer, GeForge and GPUBreach reach host root from GPU page tables; GHost in the Shell; WarpGuard CFI', a('S&P', GDDRHAMMER) + ', ' + a('S&P', GEFORGE) + ', ' + a('arXiv', GPUBREACH) + ', ' + a('S&P', GHOST)],
 ['August–October 2026', 'GPUThor defeats ECC on Ampere workstation GPUs; CHERI-SIMT at ASPLOS; GPUArmor in TACO', a('CCS', GPUTHOR_DOI) + ', ' + a('ASPLOS', CHERI_SIMT) + ', ' + a('TACO', GPUARMOR)]])

essay('The short answer', 'SHORT|ANSWER', [
 "Yes, performance is being bought with security, but not uniformly. Look at where protection sits. The parts of a GPU system that an operating-system vendor or a cloud provider controls, the driver's privilege boundary, the IOMMU, firmware signing, the partitioning of a GPU between tenants, the encryption of traffic between a confidential virtual machine and the GPU, have been hardened generation by generation, and NVIDIA's Rubin platform extends confidential computing across a whole rack. The parts that belong to the kernel's own execution, its stack, its pointers, its buffers, its local memory and registers, have almost none of the protections that CPUs added after 1996: no hardware shadow stack, no tagging, no bounds, weak randomization, and, on several vendors until 2024, no guarantee that the previous kernel's data had been cleared.",
 "Three things changed in 2024 to 2026. Researchers showed that the inside of a kernel matters: buffer overflows in CUDA lead to code injection, return-oriented programming and, through unified memory, to host memory; Rowhammer in GDDR6 reaches GPU page tables and then the host, with or without ECC. The workloads changed: an LLM server keeps other users' prompts and activations in the same memory a co-tenant kernel could reach. And the cost of fixing it was measured: research prototypes put hardware memory safety for GPUs at 1.6 to 8 percent, far below what CPUs pay, because thousands of threads share the same bounds.",
 f"What is exploited in the wild is still mostly the old layer. Of the {N_GPU} GPU-stack entries in CISA's catalog of exploited vulnerabilities that we classified, {MOB} are mobile GPU kernel drivers, {BRW} are the browser's GPU and graphics stack and {WIN} are the Windows graphics kernel and compositor; none is in a data-center GPU from NVIDIA or AMD. The data-center attack surface that matters today is the software around the GPU, drivers, container toolkits, monitoring agents and inference servers, while the hardware attacks of 2026 show where the next problems will come from."])

h.part = None
opener(1, 'The CPU baseline', 'WHAT CPUS|LEARNED', 'Thirty years of mitigations, from non-executable pages to capabilities, and what each one costs.')

essay('Thirty years of mitigations', 'THIRTY|YEARS', [
 "The modern CPU mitigation stack is a sediment of responses. After stack-smashing became routine in the 1990s, compilers added canaries, a random value placed between a function's buffers and its return address and checked before returning; operating systems made data pages non-executable (NX on x86, XN on Arm), so that injected bytes could not run; and they randomized the addresses of the stack, heap, libraries and eventually the kernel (ASLR, KASLR), so that an attacker could not know where to jump. Attackers answered with return-oriented programming, which reuses existing instruction sequences ending in returns, and with information leaks that defeat randomization; " + a('0.12', BF_STACK) + " covers that history for the stack.",
 "The second wave enforced control flow in hardware. Intel's Control-flow Enforcement Technology adds a " + a('shadow stack', SHSTK) + ", a second stack that only special instructions can write, holding a copy of every return address; a mismatch on return faults. Its indirect-branch tracking requires every indirect call or jump to land on a marker instruction. Arm added the equivalent pieces separately: branch target identification (BTI), pointer authentication (PAC), which signs return addresses and pointers with a key in their unused upper bits, and, in Armv9.4, the " + a('Guarded Control Stack', GCS) + ". Linux enabled user-space shadow stacks on x86 in 2023 and on Arm in 2025.",
 "The third wave targets memory safety itself. Arm's Memory Tagging Extension assigns a 4-bit tag to every 16-byte granule and to every pointer, and checks that they match on access; " + a('Android', MTE_ANDROID) + " ships it on Pixel phones and Apple's " + a('Memory Integrity Enforcement', APPLE_MIE) + " makes an enhanced variant always on in its 2025 devices. CHERI goes further, replacing pointers with " + a('capabilities', CHERI_ISA) + " that carry bounds and permissions checked by hardware on every access. None of this is free, and none is unbreakable: " + a('PACMAN', PACMAN) + " forged pointer signatures with speculative execution and " + a('TikTag', TIKTAG) + " leaked MTE tags the same way."])

essay('Privilege, devices and speculation', 'RINGS AND|WALLS', [
 "Below the program, CPUs separate privilege levels: the kernel runs in a more privileged ring than user code, and since the 2010s SMEP and SMAP (PXN and PAN on Arm) stop the kernel from executing or casually reading user pages, closing a family of kernel exploits. Devices are kept in their place by the IOMMU, which translates and checks every DMA a device issues, so a network card or a GPU cannot read arbitrary host memory. Virtualization adds a further level, with second-stage page tables for each guest.",
 "Speculative execution taught the industry that performance features leak. " + a('Spectre', SPECTRE) + " (2018) showed that a CPU's predictions run ahead of checks and leave traces in caches; the responses, retpolines (" + a('Google\'s note', RETPOLINE) + "), indirect-branch restrictions, barrier instructions and the flushing of predictor state on context switches, cost from a few percent to tens of percent on some system-call-heavy workloads, and have been revisited every year since. The lesson that matters for GPUs is that the CPU vendors accepted those costs, under pressure, for shared machines.",
 "Finally, trusted execution environments protect code from the operating system itself: Intel SGX enclaves, then confidential virtual machines with AMD SEV-SNP, Intel TDX and Arm CCA, which encrypt guest memory with keys the hypervisor cannot read and produce attestation reports a remote party can check. A GPU attached to such a guest is, by default, outside it; part 9 is about how that was fixed."])

table('The CPU mitigation stack', ['Mechanism', 'Stops', 'Typical cost', 'Known bypass class'], [
 ['NX / DEP', 'Running injected data', 'None (page-table bit)', 'Code reuse (ROP, JOP)'],
 ['ASLR / KASLR', 'Knowing where code and data are', 'Small', 'Information leaks, side channels'],
 ['Stack canaries', 'Linear stack overwrites of return addresses', '~1% (instrumented functions)', 'Leaks; non-linear writes'],
 ['Shadow stack (CET, GCS)', 'Return-address corruption', 'Low single digits', 'Forward edges; data-only attacks'],
 ['IBT / BTI', 'Indirect jumps to arbitrary code', 'Near zero', 'Coarse targets; calls to valid entries'],
 ['PAC', 'Forged pointers and return addresses', 'Low single digits', 'Signing gadgets; speculation (PACMAN)'],
 ['MTE / EMTE', 'Many spatial and temporal memory errors', '~1–10% depending on mode', '4-bit tags guessable; speculation (TikTag)'],
 ['CHERI', 'Spatial errors, pointer forgery', 'Few percent in prototypes', 'Temporal safety needs extra work'],
 ['SMEP/SMAP, PXN/PAN', 'Kernel executing or reading user pages', 'Near zero', 'Kernel-only gadgets'],
 ['IOMMU', 'Devices reading arbitrary memory', 'Some DMA overhead', 'Misconfiguration; shared mappings'],
 ['Spectre mitigations', 'Speculative leaks across boundaries', 'Few to tens of percent', 'New variants each year'],
 ['TEEs (SGX, SEV-SNP, TDX, CCA)', 'Hypervisor and OS reading guest memory', 'Low to moderate', 'Side channels, interface bugs']],
 'Costs are typical published ranges and vary by workload and implementation; this table is a summary, and the linked sources and the companion article 0.12 give detail.')

opener(2, 'How a GPU runs code', 'THE GPU|MODEL', 'Warps, memory spaces, the per-thread stack, page tables and drivers, and why the inside of a kernel has so few guards.')

essay('Warps and memory spaces', 'WARPS', [
 "A GPU runs thousands of threads in groups of 32 (NVIDIA's warps) or 32 to 64 (AMD's wavefronts), each group executing one instruction stream in lockstep on a streaming multiprocessor; " + a('3.03', BF_GPU) + " and " + a('2.02', BF_GPUCH) + " explain the execution model. A kernel sees several memory spaces: global memory in GDDR or HBM, shared by all threads and backed by the GPU's virtual memory; shared memory (AMD's LDS, Apple's threadgroup memory, the \"local memory\" of OpenCL and Vulkan), a fast on-chip scratchpad per block of threads; a register file that is enormous by CPU standards, tens of thousands of registers per multiprocessor; constant memory; and, confusingly in CUDA, \"local memory\", per-thread storage in global memory used for spills, arrays and the call stack.",
 "That stack matters. Since the Fermi generation in 2010, CUDA has supported real function calls, recursion and function pointers, with each thread keeping a stack in its local memory. C++ virtual functions, callbacks in libraries such as cuFFT and device-side function tables all put control-flow data in memory a buggy kernel can overwrite. " + a('Guo, Zhang and Yang', GUO24) + " reverse-engineered where return addresses live, and " + a('Roels, Jacobs and Volckaert', WOULDA) + " studied what NVIDIA's machine code (SASS) does with them.",
 "Each GPU context has its own page tables, managed by the driver and, on recent NVIDIA GPUs, partly by the GPU System Processor, a RISC-V core running signed firmware. The page tables themselves live in GPU memory, which is why Rowhammer in GDDR6 matters so much (part 6). Pages can be marked read-only, but, as Guo and coauthors found from the page-table format NVIDIA has published, there is no executable bit: on the GPUs they studied, data pages could be executed and code pages written, the W^X rule that CPUs adopted twenty years ago not being enforced."])

essay('What a GPU protects', 'WHAT IT|HAS', [
 "The protections a GPU has are mostly at its edges. Contexts are isolated by separate virtual address spaces, so one process's kernel cannot name another's buffers. Firmware has been signed and authenticated since NVIDIA's Volta (2017), with encrypted firmware, revocation and fault-injection countermeasures added through Turing and Ampere and an on-die hardware root of trust in Hopper, according to " + a('NVIDIA', H100_CC) + ". ECC protects HBM on data-center parts and can be enabled on GDDR6 workstation cards. The host's IOMMU limits which system memory the GPU can reach.",
 "For sharing, NVIDIA offers three modes. Time-slicing runs contexts one after another. The " + a('Multi-Process Service', MPS) + " runs several processes' kernels at once; NVIDIA's documentation states that MPS clients have fully isolated address spaces but only limited error containment, a fatal fault in one client being reported to all clients sharing the GPU, and that its multi-user mode drops isolation between users. " + a('Multi-Instance GPU', MIG) + " (MIG, since the A100) partitions the multiprocessors, L2 cache banks, memory controllers and DRAM buses into instances with separate paths through the memory system. On top of these, Hopper, Blackwell and Rubin offer confidential computing.",
 "What a kernel's own execution has is thin. NVIDIA's " + a('Compute Sanitizer', SANITIZER) + " detects out-of-bounds and uninitialized accesses, races and leaks, but as a debugging tool with large slowdowns, not something left on in production. Roels and coauthors found that the device-side mitigations that do exist, stack canaries and address-space randomization, are \"even less secure than their CPU counterparts\". There is no hardware shadow stack, no branch-target marking, no pointer authentication, no memory tagging and, per Guo and coauthors, no non-executable bit in NVIDIA's page-table entries, on any shipping discrete GPU we could find documented."])

essay('Why GPUs skipped the guards', 'WHY', [
 "Four reasons recur in the literature. The first is heritage: GPUs began as fixed-function graphics pipelines and then ran shaders, small programs written by a handful of engines and drivers, with no calls, no pointers and no stack to smash. General-purpose computing arrived through that door, and the security model followed the graphics one: protect the driver and the display, trust the shader.",
 "The second is the single-tenant assumption. For most of their history a GPU belonged to one user, and a kernel that corrupted its own memory hurt only its owner. The third is throughput economics. A GPU spends its area and power on arithmetic and bandwidth; every extra bit of metadata per pointer is multiplied by tens of thousands of registers and every extra check by thousands of threads, and the market rewards the benchmark. The " + a('CHERI-SIMT', CHERI_SIMT) + " authors note that a naive capability design would more than double the register file, the most expensive structure on the chip.",
 "The fourth is opacity. NVIDIA does not document its machine code, page-table formats, memory mapping or the mitigations in its DRAM, so defenders and attackers alike reverse-engineer them, and published attacks often begin with months of such work. That has slowed attackers, but it has also kept GPUs out of the open scrutiny that hardened CPUs, and it means that when a hardware weakness is found there is often no software layer that can fix it. The GPUThor authors say as much about their Rowhammer attack: no patch is possible without new hardware."])

table('Memory spaces of a GPU kernel and their protection', ['Space', 'Where', 'Who can reach it', 'Protection in 2026', 'Known problems'], [
 ['Global memory', 'GDDR/HBM, virtual', 'All threads of the context', 'Per-context page tables; ECC on HBM', 'Overflows between buffers; Rowhammer on GDDR6'],
 ['Per-thread local memory (stack)', 'Global memory', 'One thread, by convention', 'None beyond page tables', 'Stack overflows, return addresses, ROP'],
 ['Shared / threadgroup / LDS', 'On-chip SRAM', 'One block of threads', 'Cleared between kernels on some vendors', 'LeftoverLocals (2024)'],
 ['Registers', 'On-chip register file', 'One thread', 'Initialization varies', 'Uninitialized reads (Whispering Pixels)'],
 ['Host memory via unified/HMM mappings', 'System DRAM', 'GPU kernels with mappings', 'IOMMU, driver page tables', 'GPU-to-host corruption (GHost)'],
 ['Page tables', 'GPU memory', 'Driver and GSP', 'Not writable by kernels', 'Rowhammer flips (GeForge, GPUBreach)'],
 ['Firmware', 'GSP, microcontrollers', 'Vendor', 'Signed, encrypted, measured', 'Driver interface bugs']],
 'Compiled from the sources discussed in parts 2 to 7.')
