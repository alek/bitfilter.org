# Decision table, settled and open, open problems, assessment, glossary, reading list and colophon of article 7.06,
# run from gen91.py.

table('A practitioner\'s decision table', ['Situation', 'Use', 'Why', 'Watch for'], [
 ['Dense float32/float64, any size, CPU', 'Vendor BLAS (Accelerate, MKL, OpenBLAS, BLIS)', 'Blocked n³ at near peak; matrix units only reachable through them', 'Thread count: matrix units may be shared per cluster'],
 ['Dense, GPU, standard shapes', 'cuBLAS / rocBLAS / CUTLASS', 'Tensor cores, TMA pipelines, tuned tile heuristics', 'Wave quantization on odd shapes'],
 ['Small M or N, large K (decode-time projections)', 'Split-K or Stream-K kernels', 'Restores parallelism the output tiling lacks', 'Reduction cost and determinism'],
 ['Many small products (MoE, batches)', 'Grouped or batched GEMM; block-sparse kernels', 'One launch, no padding', 'Load imbalance across experts'],
 ['Float64 on AI-first GPUs', 'Emulated FP64 (Ozaki-I/II) with dynamic precision', 'Integer throughput dwarfs FP64', 'Wide exponent ranges; check whole algorithms, not just products'],
 ['FP8/FP4 training or inference', 'Block-scaled formats, FP32 accumulation, chunked promotion', 'Throughput doubles per halving of width', 'Accumulator precision inside the MMA'],
 ['Huge dense products, accuracy normwise is enough', 'One or two Strassen levels fused into packing', '~10% at n ≈ 8,000 in our test; more in published fused kernels', 'Entrywise error on badly scaled inputs'],
 ['Complex products', '3M (or vendor 2M on integer units)', 'A quarter fewer real products', 'Imaginary part only normwise accurate'],
 ['Distributed, many nodes', 'SUMMA; 2.5D/COSMA when memory allows copies', 'Attains communication lower bounds', 'Network topology; overlapping communication'],
 ['Only an estimate needed, mass concentrated in few inner indices', 'Norm-proportional sampling or sketching', 'Cost proportional to samples', 'Useless when the product cancels'],
 ['Boolean or small-integer matrices', 'Bit-packed kernels, Four Russians, int8 GEMM', 'Outside the algebraic model', 'Overflow in accumulators'],
 ['Theoretical analysis of an algorithm using matrix multiplication', 'ω = 9/4 (arithmetic circuits), α = 1/2', 'Proved in 2026; verify the model matches', 'Bounds for Boolean computation remain open']])

table('Settled and open, December 2026', ['Question', 'State of evidence', 'Main sources'], [
 ['Is ω = 2?', 'No: ω = 9/4 for arithmetic circuits', a('OpenAI', OMEGA94_TIGHT) + '; ' + a('7.03', BF_CC)],
 ['Is ω ≤ 9/4?', 'Yes, with three human proofs', a('Lü', LU) + ', ' + a('AvdBZ', AVZ) + ', ' + a('Doğan et al.', OMEGA94_EXPO)],
 ['What is α?', '1/2 (Lean statement); paper proves 1/2 ≤ α ≤ 2/3', a('Lean scope', LEAN_SCOPE)],
 ['Does Boolean matrix multiplication need n^{9/4}?', 'Open', a('Gasarch', OMEGA_REFLECT)],
 ['Rank of 3×3 multiplication', 'Open: 19 to 23', a('Bläser', BLASER03) + ', ' + a('Laderman', LADERMAN)],
 ['Best 4×4 rank over the rationals', '48; 47 known only over GF(2)', a('DPS', DPS48) + ', ' + a('AlphaTensor', ALPHATENSOR)],
 ['Are fast algorithms stable?', 'Normwise yes; componentwise no', a('DDHK', DDHK) + ', ' + a('Higham', HIGHAM90) + ', our test'],
 ['Does Strassen pay on modern CPUs?', 'Marginally at large n, more with fused packing', a('Huang et al.', STRASSEN_RELOADED) + '; our test'],
 ['Can integer units replace FP64?', 'For products yes, with dynamic precision; for algorithms, case by case', a('Hoefler group', HOEFLER_OZ) + ', ' + a('cuBLAS', CUBLAS_EMU2) + ', ' + a('inversion study', TRI_INV)],
 ['Is the laser method exhausted?', 'Yes for CW powers; superseded', a('Ambainis–Filmus–Le Gall', AFL) + ', ' + a('Alman–VW', AVW_LIMITS)]])

table('Open problems', ['Problem', 'Status, December 2026', 'Why it matters', 'What a resolution would change'], [
 ['Human verification of ω ≥ 9/4', 'Lean proof (division-free); no human check', 'The lower bound rests on a 111-page argument', 'Confidence, and an understanding of why'],
 ['Boolean and word-RAM lower bounds', 'Nothing beyond n² log-factor results', 'Real computers manipulate bits', 'Whether bit tricks can beat 9/4'],
 ['Rank of 3×3, 4×4', '19–23; 4×4 between known lower bounds and 48 (47 in char 2)', 'Small schemes are what can run', 'Better practical recursive algorithms'],
 ['Practical algorithms below n^{2.78}', 'Best small-format exponent 2.774 (3×3×6:40)', 'The distance from Strassen to 9/4 is unexploited', 'Faster large dense products, if constants allow'],
 ['Componentwise-stable fast algorithms', 'None known with ω < 3', 'Scaled problems need entrywise accuracy', 'Fast algorithms inside solvers'],
 ['Optimal low-precision emulation', 'Lower bounds for the Ozaki family (2026)', 'Hardware is moving to narrow formats', 'FP64 science on AI hardware'],
 ['Communication-optimal kernels for every shape and hierarchy', 'Asymptotically known; constants by tuning', 'Kernels are mostly data movement', 'Less hand-tuning per chip'],
 ['Explicit tensors of high border rank', '3n − o(n) (Lovitz 2026); flattenings capped', 'Route to algebraic lower bounds', 'Stronger bounds in algebraic complexity']])

essay('Assessment', 'ASSESSMENT', [
 "Matrix multiplication ended 2026 with its central theoretical question answered and its practice unchanged. The exponent is 9/4 for arithmetic circuits: upper bound proved by a machine-written manuscript and re-proved by humans in three ways within six weeks, lower bound proved by a machine-written manuscript with a formal proof and no human verification yet. Fifty-five years of improvements that looked like slow convergence toward 2 were convergence toward the limit of one method, and the barrier theorems that said so were correct. The answer is a clean number, which is some evidence that it is right; the proof's route, through tensor networks and the geometry of spectral points, is a sign that nobody would have found it by continuing the old line.",
 "None of this changes how matrices are multiplied. The cubic algorithm, blocked to attain the Hong–Kung bound and run on matrix units, is within a small factor of every machine's peak, and the fast algorithms that could replace it gain about 10 percent at large sizes while losing componentwise accuracy. What has changed practice in the last decade is precision: narrow formats with block scaling for AI, and, newly, the emulation of float64 by exact integer products, which reverses the old trade and spends cheap arithmetic to buy accuracy. That is where algorithmic ideas, bilinear counting, Chinese remaindering, lower bounds on the number of products, are now being applied to real hardware.",
 "The two halves meet in one place. A bilinear scheme is a finite certificate, checkable in milliseconds, and searching for good ones has become a benchmark for automated discovery, from AlphaTensor and flip graphs to AlphaEvolve and the language-model proofs of 2026. The same habit, small objects with exact verification, is what made the 2026 results checkable at all. For an engineer the summary is short: use the library, watch the accumulator, consider emulation for float64, and treat any claim of a faster general GEMM with the error analysis in hand."])

shout('Closing', 'NINE|FOURTHS')

lines('Glossary', [
 ('GEMM', 'General matrix-matrix multiply, C ← αAB + βC, the BLAS level-3 routine.'),
 ('ω', 'The exponent of matrix multiplication: the infimum of τ such that n×n products take O(n^τ) arithmetic operations. 9/4 for arithmetic circuits, as of November 2026.'),
 ('α', 'The dual exponent: the largest t such that n×n<sup>t</sup> times n<sup>t</sup>×n costs n<sup>2+o(1)</sup>. 1/2 per the 2026 formalization.'),
 ('Tensor rank, border rank', 'The fewest rank-one terms summing to a tensor, exactly or in the limit; for matrix multiplication, the fewest multiplications of a bilinear algorithm.'),
 ('Bilinear algorithm', 'An algorithm whose multiplications each take a linear form in A times a linear form in B.'),
 ('Laser method', 'Strassen\'s technique for extracting many independent matrix products from tensor powers, the basis of every bound from 1986 to August 2026.'),
 ('Flip graph', 'A graph whose vertices are schemes for a format and whose edges are local rewrites preserving the tensor; random walks on it find low-rank schemes.'),
 ('Roofline', 'A bound on a kernel\'s speed: the smaller of peak arithmetic and bandwidth times arithmetic intensity.'),
 ('Packing', 'Copying blocks of A and B into contiguous buffers in the order the micro-kernel reads them.'),
 ('Micro-kernel', 'The innermost routine of a GEMM, keeping a small block of C in registers or a matrix tile.'),
 ('Tensor core, SME, AMX', 'Matrix-multiply units on GPUs, Arm CPUs and Intel CPUs.'),
 ('Split-K, Stream-K', 'Dividing the inner dimension, or the total inner-loop work, among processors.'),
 ('Block scaling', 'Sharing one scale factor among a small block of narrow values (MX: 32 values, NVFP4: 16).'),
 ('Ozaki scheme', 'Emulating a high-precision product with exact low-precision integer products, by slicing (I) or Chinese remaindering (II).'),
 ('3M', 'Complex matrix multiplication with three real products instead of four.'),
 ('Galactic algorithm', 'An asymptotically best algorithm that would win only on inputs too large to exist.')])

lines('Reading list', [
 ('Foundations', a('Strassen 1969', STRASSEN69) + '. ' + a('Winograd 1971', WINOGRAD71) + '. ' + a('Bini et al. 1979', BINI79) + '. ' + a('Schönhage 1981', SCHONHAGE) + '. ' + a('Pan\'s 1984 survey', PAN84) + '. ' + a('Strassen, asymptotic spectrum', STRASSEN88) + '.'),
 ('The laser method', a('Coppersmith–Winograd', CW90) + '. ' + a('Vassilevska Williams 2012', VW12) + '. ' + a('Le Gall 2014', LEGALL14) + '. ' + a('Duan–Wu–Zhou', DWZ) + '. ' + a('More asymmetry', ADVXXZ) + '. ' + a('Dupont et al.', DUPONT) + '. ' + a('Ambainis–Filmus–Le Gall', AFL) + '. ' + a('Alman–Vassilevska Williams, limits', AVW_LIMITS) + '.'),
 ('Groups and lower bounds', a('Cohn–Umans', CU03) + '. ' + a('Cap sets and the group approach', BCCG) + '. ' + a('Bläser 3×3', BLASER03) + '. ' + a('Landsberg–Michałek', LANDSBERG_MICHALEK) + '. ' + a('Lovitz 2026', LOVITZ) + '.'),
 ('2026', a('ω ≤ 9/4', OMEGA94_UP) + '. ' + a('Exposition and barriers', AVZ) + '. ' + a('Tensor value proof', OMEGA94_EXPO) + '. ' + a('ω = 9/4', OMEGA94_TIGHT_PDF) + '. ' + a('Tensor geometry', TENSOR_GEOM) + '. ' + a('Gasarch\'s reflection', OMEGA_REFLECT) + '. ' + a('7.03', BF_CC) + '.'),
 ('Small formats', a('AlphaTensor', ALPHATENSOR) + '. ' + a('Flip graphs', FLIPS) + '. ' + a('Symmetric flip graphs', FLIPS_SYM) + '. ' + a('4×4:48 rational', DPS48) + '. ' + a('Perminov 2026', PERMINOV) + '. ' + a('Lille catalog', FMM) + '.'),
 ('Numerics', a('Higham 1990', HIGHAM90) + '. ' + a('Fast matrix multiplication is stable', DDHK) + '. ' + a('Improving stability', BBDLS) + '. ' + a('Grading the BLAS', BLAS_GRADE) + '. ' + a('3M', HIGHAM3M) + '.'),
 ('Communication', a('Hong–Kung', HONG_KUNG) + '. ' + a('Irony–Toledo–Tiskin', ITT) + '. ' + a('Graph expansion and Strassen', BDHS_FAST) + '. ' + a('2.5D', SOLOMONIK) + '. ' + a('COSMA', COSMA) + '.'),
 ('Kernels and hardware', a('Goto–van de Geijn', GOTO) + '. ' + a('BLIS', BLIS) + '. ' + a('Roofline', ROOFLINE) + '. ' + a('Stream-K', STREAMK) + '. ' + a('CUTLASS', CUTLASS_GH) + '. ' + a('Triton', TRITON) + '. ' + a('SME on M4', JENA_SME) + '. ' + a('3.03 GPU pearls', BF_GPU) + '. ' + a('5.06 accelerators', BF_ACCEL) + '. ' + a('2.01 CPUs', BF_CPU) + '.'),
 ('Precision and emulation', a('FP8 formats', FP8) + '. ' + a('Microscaling', MX) + '. ' + a('Ozaki 2012', OZAKI12) + '. ' + a('Ozaki II', OZAKI2) + '. ' + a('A family of schemes', HOEFLER_OZ) + '. ' + a('cuBLAS Ozaki-II', CUBLAS_EMU2) + '.'),
 ('Fast and approximate in practice', a('Strassen reloaded', STRASSEN_RELOADED) + '. ' + a('Benson–Ballard', BENSON_BALLARD) + '. ' + a('Drineas–Kannan–Mahoney', DKM) + '. ' + a('MADDNESS', MADDNESS) + '. ' + a('Wikipedia\'s table of bounds', WIKI_MM) + '.')])

FMT = lambda x: f'{x:,.0f}'
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 7.06, December 26, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Demonstration</dt><dd>scripts/demo91.py, run {D['started']} on a shared {D['kernels']['cpu']} laptop (10 cores, 24 GB; load average {D['load_start']:.0f} at the start and {D['load_end']:.0f} at the end), total {D['total_seconds'] / 60:.0f} minutes. (1) Schemes checked exactly against the Brent equations: Strassen's and Winograd's written out in the script; Laderman's from A. I. Perminov's repository; AlphaTensor's integer 3×3:23 and GF(2) 4×4:47 from DeepMind's released files; the rational 4×4:48 from the Lille catalog. (2) Flip-graph random walks over GF(2) in Python from the standard algorithm, five 2×2 walks of up to 20 seconds and sixty more of up to 5, three 3×3 walks, two 60-second 3×3 walks aimed at 22 and two 150-second 4×4 walks. (3) Four C kernels (scripts/demo91_kern.c, clang -O3 -mcpu=native -ffast-math) and Accelerate through NumPy {D['kernels']['numpy']}, with VECLIB_MAXIMUM_THREADS=1 or unset; NumPy's matmul printed spurious floating-point warnings from Accelerate, a known NumPy issue, and results agree with a float64 reference. (4) torch {D['gpu']['torch']} on the M4 GPU (MPS), three trials of best-of-4 to 10, spread reported in the script's output. (5) Memory bandwidth from a 512 MB copy. (6) Strassen and Winograd in NumPy over sgemm. (7) Rounding error at n = 2,048 in float32 against float64, three input distributions. (8) Accumulation of float16 products, simulated. (9) Ozaki-I with int8 slices at n = 192, reference from 140-bit integer products. (10) 3M against 4M at n = 1,024. (11) Column sampling at 512×8,192×512. (12) Operation counts and the 2026 rectangular formula. Figures by scripts/art91.py; numbers in scripts/demo91_out.json.</dd>
    <dt>Links</dt><dd>DOIs were checked against Crossref, arXiv identifiers against the arXiv API, and every other URL fetched on December 26, 2026 (scripts/demo91_linkcheck.py); the internal links were checked against the titles in scripts/articles.json.</dd>
    <dt>Sources</dt><dd>The 2026 matrix multiplication results are reported from their preprints, the README and scope documents of OpenAI's repository, the human expositions linked, and Bill Gasarch's posts; the editor has not verified the proofs, and none has been refereed. Vendor performance figures (NVIDIA's cuBLAS posts, AlphaTensor's device-specific speedups) are the vendors' own. A few background facts are given from standard references without a link: Probert's proof that 15 additions are optimal for seven-multiplication 2×2 schemes; de Groote's uniqueness theorem for Strassen's algorithm; the border rank 7 of 2×2 multiplication (Landsberg); Bini and coauthors' rank-6, border-rank-5 example; Coppersmith's 0.172 and 0.29 bounds on α; the 1978–1986 values on the exponent timeline (Pan 2.796, Schönhage 2.522, Romani 2.517, Coppersmith–Winograd 2.496, Strassen 2.479), which agree with the table on Wikipedia's page on the complexity of matrix multiplication; the Four Russians method; Valiant's parsing, Mucha–Sankowski matching and Bunch–Hopcroft reductions; Higham's form of the Strassen error bound (from Accuracy and Stability of Numerical Algorithms); Horowitz's energy figures as commonly quoted; Cannon's algorithm; the instruction shapes of Ampere and the tile sizes of Intel AMX; and the 132 streaming multiprocessors of the H100.</dd>
    <dt>Not covered</dt><dd>Sparse-times-sparse multiplication, matrix multiplication over finite fields for cryptanalysis and coding, quantum algorithms for matrix problems, and the training-side treatment of low-precision formats, which 1.12 and 6.02 cover.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('7.06', 'December 26, 2026', TITLE, SUBTITLE, DESC, 'MATRIX|MULTIPLY', "The 48 rank-one terms of a rational algorithm that multiplies 4×4 matrices with 48 multiplications, eight across and six down; each term is three 4×4 tiles, the linear forms in A and B and where the product goes in C; brighter cells are larger coefficients (1, 1/2, 1/4, 1/8), hollow cells negative ones.", body)
os.makedirs(f'{ROOT}/issues/7/articles/06', exist_ok=True)
open(f'{ROOT}/issues/7/articles/06/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
