# Note, timeline, the year's table, numbers, part 1 (what is being computed) and part 2 (bilinear algorithms and
# small formats) of article 7.06, run from gen91.py. Derived numbers used throughout are computed here.
SCH = {s['name']: s for s in D['schemes']['schemes']}
KER = D['kernels']; BL1 = KER['blas']['1']; BLA = KER['blas']['all']
def blas(n, dt='float32', th='1'): return next(r for r in KER['blas'][th] if r['n'] == n and r['dtype'] == dt)
def ck(k, n): return next((r for r in KER['c_kernels'] if r['kernel'] == k and r['n'] == n), None)
SG_PEAK = max(r['gflops'] for r in BL1 if r['dtype'] == 'float32')
SG_PEAK_N = max(BL1, key=lambda r: r['gflops'] if r['dtype'] == 'float32' else 0)['n']
DG_PEAK = max(r['gflops'] for r in BL1 if r['dtype'] == 'float64')
PK_BEST = max(r['gflops'] for r in KER['c_kernels'] if r['kernel'] == 'mm_packed')
IJK_1024 = ck('mm_ijk', 1024)['gflops']; IKJ_1024 = ck('mm_ikj', 1024)['gflops']
BLK_1024 = ck('mm_blocked', 1024)['gflops']; PK_1024 = ck('mm_packed', 1024)['gflops']
GPU = {(r['dtype'], r['n']): r for r in D['gpu']['results']}
GPU32 = max(r['gflops'] for r in D['gpu']['results'] if r['dtype'] == 'float32')
GPU16 = max(r['gflops'] for r in D['gpu']['results'] if r['dtype'] == 'float16')
GPUBF = max(r['gflops'] for r in D['gpu']['results'] if r['dtype'] == 'bfloat16')
BW = D['bandwidth']['copy_GBps']
RIDGE = SG_PEAK / BW
FL = D['flips']['runs']; FL2 = D['flips2']['runs']
FL22 = [r for r in FL if r['n'] == 2]; FL33 = [r for r in FL if r['n'] == 3]
FL33x = [r for r in FL2 if r['n'] == 3]; FL44 = [r for r in FL2 if r['n'] == 4]
ST22 = D['flips2']['steps_2x2']
CNT = D['counts']
STR = {th: {r['n']: r for r in D['strassen'][th]} for th in ('1', 'all')}
def sratio(n, key, th='1'): return STR[th][n][key] / STR[th][n]['blas']
BEST_STR = min(((sratio(n, k), n, k) for n in STR['1'] for k in STR['1'][n] if k not in ('n', 'blas')))
ERR = {r['dist']: r for r in D['error']['results']}
def er(dist, key, m='max_rel_to_absAB'): return ERR[dist][key][m]
ACC = {r['K']: r for r in D['accum']['results']}
OZ = {r['dist']: r for r in D['ozaki']['results']}
def oz_need(dist):
    f = OZ[dist]['fp64_blas']
    return next((x for x in OZ[dist]['slices'] if x['err'] <= f), None)
CX = D['complex']
SK = D['sketch']['results']
def sk(case, c): return next(r for r in SK if r['case'] == case and r['c'] == c)
def sci(x, d=1):
    m, e = f'{x:.{d}e}'.split('e'); return f'{m} × 10<sup>{int(e)}</sup>'

essay('A note before we start', 'A NOTE', [
 "Multiplying two matrices is the operation that modern computing is built to do. It is most of the arithmetic in training and running neural networks, the inner loop of dense linear algebra and scientific simulation, and, through reductions, a subroutine of algorithms for graphs, strings and shortest paths. It is also the problem on which algebraic complexity theory has spent fifty-seven years, since Volker Strassen showed in 1969 that the obvious method is not optimal. The two stories rarely meet. The theory asks how the number of arithmetic operations grows with the size n; practice asks how close a kernel comes to a chip's peak, and the answer almost always uses the obvious method.",
 "This article covers both and the places where they touch. Part 1 defines what is being computed and the three ways of counting its cost. Part 2 is bilinear algorithms: Strassen's construction, where such schemes come from, and the search for small ones by people, SAT solvers, random walks and reinforcement learning. Part 3 is the asymptotic theory up to 2024, from Bini's approximate algorithms and Schönhage's theorem to the laser method, the race to 2.371 and the barrier results. Part 4 is 2026, when machine-written proofs moved the exponent to " + tex(r'\omega\le 9/4') + " and then proved that 9/4 is optimal for arithmetic circuits. Part 5 is numerical error. Part 6 is the machine: rooflines, communication lower bounds, the anatomy of a fast kernel, matrix units on CPUs and tensor cores on GPUs, scheduling, and distributed algorithms. Part 7 is precision as an algorithmic resource, including the emulation of double precision with integer units. Part 8 asks when anything faster than the cubic algorithm pays, and what approximate multiplication buys.",
 "Earlier bitfilter articles are linked rather than repeated: " + a('7.03', BF_CC) + " places the 2026 matrix results among the year's other complexity results; " + a('3.03', BF_GPU) + " teaches GPU kernels, including tiling and tensor-core matmuls; " + a('5.06', BF_ACCEL) + " compares accelerators and their systolic arrays; " + a('2.01', BF_CPU) + " covers CPU matrix units; " + a('1.12', BF_INFRA) + " covers training clusters. Every number from our own measurements comes from " + D['kernels']['cpu'] + " laptop shared with other work; we report best-of-N timings and ratios, and say so where the spread matters."])

lines('Matrix multiplication in dates', [
 ('1969', a('Strassen', STRASSEN69) + " multiplies 2×2 matrices with 7 multiplications instead of 8 and, recursively, n×n matrices in " + tex(r'O(n^{2.81})') + " operations."),
 ('1971', a('Winograd', WINOGRAD71) + " and " + a('Hopcroft and Kerr', HOPCROFT_KERR) + " show 7 is optimal for 2×2; Winograd's variant needs 15 additions instead of 18."),
 ('1976–81', a('Laderman', LADERMAN) + " multiplies 3×3 matrices with 23 products; " + a('Pan', PAN78) + " beats Strassen's exponent (1978); " + a('Bini and coauthors', BINI79) + " introduce approximate algorithms (1979); " + a('Schönhage', SCHONHAGE) + "'s asymptotic sum inequality reaches 2.522 (1981)."),
 ('1986–90', a('Strassen', STRASSEN86) + " introduces the laser method and the asymptotic spectrum; " + a('Coppersmith and Winograd', CW90) + " reach 2.376, which stands for twenty years."),
 ('2010–24', "Stothers, " + a('Vassilevska Williams', VW12) + ", " + a('Le Gall', LEGALL14) + ", " + a('Alman–Vassilevska Williams', AVW_LASER) + ", " + a('Duan–Wu–Zhou', DWZ) + " and their successors take the bound from 2.3737 to " + a('2.371339', ADVXXZ) + "; " + a('barrier results', AFL) + " show the method cannot reach 2."),
 ('2022–25', a('AlphaTensor', ALPHATENSOR) + " finds 47 multiplications for 4×4 over GF(2); " + a('flip graphs', FLIPS) + " improve 5×5; " + a('AlphaEvolve', ALPHAEVOLVE) + " finds 48 over the complex numbers, and " + a('Dumas, Pernet and Sedoglavic', DPS48) + " make it rational."),
 ('Aug–Oct 2026', a('Dupont and coauthors', DUPONT) + " reach 2.371177 with AlphaEvolve-refined optimization; OpenAI posts " + a('ω < 2.258', OMEGA2258) + " (September 24) and " + a('ω ≤ 9/4', OMEGA94_UP) + " (October 2); " + a('Lü', LU) + ", " + a('Amanov, van den Berg and Zuiddam', AVZ) + " and " + a('Doğan and coauthors', OMEGA94_EXPO) + " extend it to every field."),
 ('Nov 2026', "OpenAI's " + a('matching lower bound', OMEGA94_TIGHT) + ": every formal arithmetic circuit for n×n matrix multiplication needs at least " + tex(r'\lceil n^{9/4}/2\rceil') + " multiplication or division gates, so " + tex(r'\omega=9/4') + "; the " + a('formalization', LEAN_SCOPE) + " also states the rectangular exponents.")])

table('The year in matrix multiplication', ['Result', 'Source', 'Checked how', 'What it means'], [
 ['ω < 2.371177', a('Dupont et al.', DUPONT) + ', August', 'Human paper; numerical optimization', 'Last step of the laser-method lineage'],
 ['ω < 2.258, α > 0.465', a('OpenAI', OMEGA2258) + ', September 24', 'Certificate replay scripts', 'First break with the Coppersmith–Winograd tensor'],
 ['ω ≤ 9/4 over ℂ', a('OpenAI', OMEGA94_UP) + ', October 2', 'Re-proved by humans', 'Polynomial-multiplication tensors replace CW'],
 ['ω ≤ 9/4 over every field', a('Lü', LU) + '; ' + a('Amanov–van den Berg–Zuiddam', AVZ) + '; ' + a('Doğan et al.', OMEGA94_EXPO), 'Human preprints, October–November', 'The upper bound holds in any characteristic'],
 ['ω ≥ 9/4 for arithmetic circuits', a('OpenAI', OMEGA94_TIGHT_PDF) + ', November 24', 'Lean (division-free circuits); no human check yet', 'ω = 9/4 exactly; ω = 2 is false'],
 ['Rectangular exponents, α = 1/2', a('Lean scope document', LEAN_SCOPE), 'Lean statement; paper proves 1/2 ≤ α ≤ 2/3', 'A closed formula for every shape'],
 ['Superlinear Boolean circuits for element distinctness', a('Weis', WEIS), 'Lean, two circuit libraries', 'First consequence outside algebra'],
 ['3SUM and APSP hypotheses refuted', a('Alman–Vassilevska Williams', AVW_3SUM), 'Human paper', 'From a faster thin matrix product'],
 ['4×4×10 with 115 products; 79 small formats improved', a('Perminov', PERMINOV), 'Schemes published and checkable', 'Machine search continues at small sizes'],
 ['FP64 GEMM 5.5× faster on integer tensor cores', a('NVIDIA cuBLAS', CUBLAS_EMU2) + ', November', 'Vendor measurement', 'Double precision by emulation ships']],
 'Status as of December 26, 2026, from the papers, repositories and posts linked. 7.03 gives the wider context of the year\'s machine-written proofs; Part 4 here explains the matrix results.')

S48 = SCH['4x4:48 rational (Dumas, Pernet, Sedoglavic)']; S47 = SCH['AlphaTensor 4x4:47 (GF(2))']
table('The demonstration in numbers', ['Measure', 'Value'], [
 ['Schemes verified exactly against the Brent equations', f"{sum(1 for s in D['schemes']['schemes'] if s['verified'])} of {len(D['schemes']['schemes'])}, from 2×2:7 to 4×4:48 (rational) and 4×4:47 (GF(2) only)"],
 ['Flip-graph walks over GF(2), standard algorithm to 7 (2×2) and 23 (3×3)', f"median {st.median(ST22):.0f} flips for 2×2; {min(r['steps'] for r in FL33):,} to {max(r['steps'] for r in FL33):,} flips for 3×3"],
 ['Textbook triple loop in C, n = 1024', f'{IJK_1024:.1f} GFLOP/s'],
 ['Packed, register-blocked C kernel, best', f'{PK_BEST:.0f} GFLOP/s'],
 ['Accelerate sgemm, one thread, best (n = ' + f'{SG_PEAK_N})', f'{SG_PEAK:,.0f} GFLOP/s, {SG_PEAK / IJK_1024:,.0f}× the triple loop'],
 ['Accelerate dgemm, one thread, best', f'{DG_PEAK:,.0f} GFLOP/s'],
 ['M4 GPU through torch.mps, float32 / float16', f'{GPU32:,.0f} / {GPU16:,.0f} GFLOP/s'],
 ['Best Strassen-over-BLAS time against BLAS', f"{BEST_STR[0]:.2f}× (n = {BEST_STR[1]}, {BEST_STR[2].replace('_L', ', levels ')})"],
 ['Float16 accumulator, 16,384-term dot products, median relative error', f"{ACC[16384]['fp16_acc']:.2f}, against {sci(ACC[16384]['fp32_acc'])} in float32"],
 ['Int8 slices to reach float64 accuracy (Ozaki I, well-scaled inputs)', f"{oz_need('uniform')['s']} slices, {oz_need('uniform')['products']} integer products"]])

# ---------------------------------------------------------------- Part 1
opener(1, 'What is being computed', 'THE|PRODUCT', 'The definition, the tensor that encodes it, and the three costs that theory and practice count: operations, products and words moved.')

essay('One definition, three costs', 'COSTS', [
 "For an n×m matrix A and an m×p matrix B, the product C = AB has entries " + tex(r'C_{ik}=\sum_{j} A_{ij}B_{jk}') + ". Written out, that is nmp multiplications and nearly as many additions: " + tex(r'2n^3-n^2') + " operations for square matrices. Everything in this article is about doing better than that count, or about doing that count faster than anyone else.",
 "Three measures of cost matter, and they disagree. The <b>arithmetic cost</b> counts additions and multiplications; it is what the exponent ω measures, as the infimum of the τ for which n×n matrices can be multiplied in " + tex(r'O(n^{\tau})') + " operations. The <b>bilinear rank</b> counts only the multiplications of a linear form in A by a linear form in B, treating additions as free; for recursive algorithms it determines the exponent, because additions at one level are cheap compared with the products at the next. The <b>communication cost</b> counts words moved between levels of memory, or between processors; on every computer built since about 1990, it decides how fast a matrix multiplication actually runs.",
 "The classical algorithm is optimal for none of the first two, and nearly optimal for the third: Hong and Kung proved in 1981 that it must move " + tex(r'\Omega(n^3/\sqrt{M})') + " words through a fast memory of M words, and blocked implementations attain that bound (Part 6). That is the central fact of practice. Fast algorithms reduce arithmetic, but they move more data per operation, their constants are larger, and their numerical error is weaker. On hardware whose arithmetic is nearly free and whose memory traffic is not, the cubic algorithm wins for all but very large matrices."])

math('The matrix multiplication tensor', [
 ('The bilinear map', r'C_{ik}=\sum_{j=1}^{m} A_{ij}B_{jk},\qquad 1\le i\le n,\ 1\le k\le p'),
 ('As a tensor', r'\langle n,m,p\rangle=\sum_{i=1}^{n}\sum_{j=1}^{m}\sum_{k=1}^{p} a_{ij}\otimes b_{jk}\otimes c_{ki}\ \in\ \mathbb{F}^{nm}\otimes\mathbb{F}^{mp}\otimes\mathbb{F}^{pn}'),
 ('Rank', r'R(T)=\min\Big\{r:\ T=\sum_{t=1}^{r}u_t\otimes v_t\otimes w_t\Big\}'),
 ('Product of tensors', r"\langle n,m,p\rangle\otimes\langle n',m',p'\rangle=\langle nn',mm',pp'\rangle"),
 ('Exponent from one scheme', r'R(\langle n,n,n\rangle)\le r\ \Longrightarrow\ \omega\le\log_n r;\qquad R(\langle n,m,p\rangle)\le r\ \Longrightarrow\ \omega\le \frac{3\log r}{\log nmp}')],
 'The third factor is indexed by (k, i), the transpose of C, so that the tensor is symmetric under cycling its three factors. A rank decomposition with r terms is exactly a bilinear algorithm with r multiplications: u and v are the linear forms in A and B, w says where each product goes. Tensoring a scheme with itself multiplies sizes and ranks, which is why one good small scheme gives an exponent bound for all sizes.')

essay('Why the bilinear model', 'BILINEAR', [
 "Strassen proved in 1973 (" + a('Vermeidung von Divisionen', STRASSEN73) + ") that divisions do not help: any arithmetic circuit for a set of quadratic forms can be converted into one without divisions at a constant-factor cost, and its nonscalar multiplications can be made bilinear, separating the entries of A from those of B, at a factor of at most two. So the exponent of matrix multiplication is the same whether one counts all operations in all arithmetic circuits or only the products in bilinear algorithms, and ω can be defined through tensor rank: " + tex(r'\omega=\inf\{\tau: R(\langle n,n,n\rangle)=O(n^{\tau})\}') + ". The factor of two reappears in the 2026 lower bound (Part 4), which counts gates, not products.",
 "Two further reductions make the theory tractable. Rank is <b>submultiplicative</b> under tensor products, so a scheme for small matrices applies recursively to large ones, by treating an n×n matrix as a k×k matrix of (n/k)×(n/k) blocks. And the rank of " + tex(r'\langle n,m,p\rangle') + " is invariant under permuting n, m and p, a fact with practical consequences: a scheme for 3×4 times 4×5 also gives schemes for the other five arrangements of those dimensions.",
 "The model has blind spots that matter later. It counts multiplications in a field or ring and ignores what the entries are, so it cannot see the tricks available for Boolean or small-integer matrices (the Four Russians method, bit packing, lookup tables), and it treats a multiplication of two 64-bit floats and two 8-bit integers the same. Real hardware does not: Part 7 is about exploiting exactly the difference between those multiplications."])

essay('Why the cubic algorithm is hard to beat', 'n³', [
 "A product of two n×n matrices reads " + tex(r'2n^2') + " numbers and performs " + tex(r'2n^3') + " operations, so its <b>arithmetic intensity</b>, operations per word of input, grows like n. Almost no other common computation has that property; a matrix-vector product, a convolution with a small filter, or an elementwise activation does a constant amount of work per word. This is why matrix multiplication is the operation hardware is designed around: it is the only one that can keep thousands of multipliers busy with data that arrives at a few hundred bytes per cycle. On our test machine, Accelerate's single-threaded sgemm reaches " + f'{SG_PEAK:,.0f}' + " GFLOP/s, while the machine's memory copies " + f'{BW:.0f}' + " GB/s: a ratio of about " + f'{RIDGE:.0f}' + " operations per byte, which any n above a few hundred supplies (Part 6).",
 "The same property makes the cubic algorithm hard to displace. A blocked kernel keeps a tile of C in registers and streams panels of A and B through caches; every word fetched from memory is used about " + tex(r'\sqrt{M}') + " times. A Strassen step replaces one product of size n with seven of size n/2 and 18 additions of size n/2, and additions have intensity below one: each reads two blocks and writes one. Each level of recursion therefore trades one eighth of the multiplications for a pass over memory, and on a machine where multiplications are cheap and memory passes are not, the trade wins only when n is large enough for the saved eighth to exceed the extra traffic. Part 8 measures where that is."])

# ---------------------------------------------------------------- Part 2
opener(2, 'Bilinear algorithms', 'SEVEN|PRODUCTS', 'Strassen\'s construction and where such schemes come from, the small formats from 2×2 to 16×16, and the search for them by hand, by SAT solvers, by random walks and by machine learning.')

math("Strassen's seven products", [
 ('Products', r'\begin{aligned}M_1&=(A_{11}+A_{22})(B_{11}+B_{22}), & M_2&=(A_{21}+A_{22})B_{11}, & M_3&=A_{11}(B_{12}-B_{22}),\\ M_4&=A_{22}(B_{21}-B_{11}), & M_5&=(A_{11}+A_{12})B_{22}, & M_6&=(A_{21}-A_{11})(B_{11}+B_{12}),\\ M_7&=(A_{12}-A_{22})(B_{21}+B_{22})\end{aligned}'),
 ('Outputs', r'C_{11}=M_1+M_4-M_5+M_7,\quad C_{12}=M_3+M_5,\quad C_{21}=M_2+M_4,\quad C_{22}=M_1-M_2+M_3+M_6'),
 ('Recursion', r'T(n)=7\,T(n/2)+18\,(n/2)^2\ \Longrightarrow\ T(n)=O(n^{\log_2 7})=O(n^{2.8074})'),
 ("Winograd's variant", r'T(n)=7\,T(n/2)+15\,(n/2)^2,\qquad \text{leading constant } 6\ \text{vs. } 7\ \text{for Strassen}')],
 "The entries A₁₁ … B₂₂ can themselves be blocks: nothing in the identities uses commutativity, which is what allows recursion. Winograd's variant (1971) reorganizes the same seven products to share sums, so each level costs 15 block additions instead of 18; Probert later showed 15 is the minimum for any seven-multiplication 2×2 scheme. Both schemes verify exactly in our demonstration.")

essay('Where the seven come from', 'DERIVATION', [
 "There is no single derivation that Strassen published; he reported the identities. The cleanest way to see why seven products suffice is through the tensor. The 2×2 multiplication tensor is a 4×4×4 array of zeros and ones with eight ones, one for each " + tex(r'a_{ij}\otimes b_{jk}\otimes c_{ki}') + ". A rank-one term is the outer product of three length-4 vectors, and a decomposition writes the array as a sum of such outer products. The obvious decomposition uses the eight ones themselves. Strassen's uses seven terms whose vectors have entries in {−1, 0, 1} and whose overlaps cancel. The first term, " + tex(r'(A_{11}+A_{22})(B_{11}+B_{22})') + ", deliberately computes four products at once, two wanted for C₁₁ and C₂₂ and two cross terms; the other six terms put the cross terms back to zero while supplying the rest.",
 "Two facts make the seven special. Seven is optimal: Hopcroft and Kerr, and independently Winograd, proved in 1971 that no bilinear algorithm multiplies 2×2 matrices with six multiplications, and the border rank (Part 3) is also seven. And the optimal algorithm is essentially unique: every seven-multiplication algorithm for 2×2 is obtained from Strassen's by the symmetries of the problem, changes of basis " + tex(r'A\mapsto XAY^{-1}') + ", " + tex(r'B\mapsto YBZ^{-1}') + ", " + tex(r'C\mapsto XCZ^{-1}') + " and cyclic permutation, a result of de Groote (1978). Those symmetries are also how later searchers move between equivalent schemes, and how Dumas, Pernet and Sedoglavic turned a complex 4×4 scheme into a rational one (below).",
 "For larger formats there is no uniqueness, no optimality proof and no structure theory. The rank of 3×3 multiplication is known only to lie between 19, by " + a('Bläser', BLASER03) + " (2003), and 23, by " + a('Laderman', LADERMAN) + " (1976); fifty years of search by hand, by " + a('SAT-based local search', HEULE) + " and by machine learning have produced thousands of inequivalent rank-23 schemes and no rank-22 one. A " + a('2025 search', PERMINOV58) + " reduced the additions in a rank-23 scheme to 58, which matters more in practice than in theory."])

lines('Small formats, best known ranks', [
 ('2×2×2', "7 (Strassen 1969); optimal. Exponent " + tex(r'\log_2 7=2.807') + "."),
 ('3×3×3', "23 (Laderman 1976); lower bound 19 (Bläser 2003). 23 gives exponent 2.854, worse than Strassen: small odd formats rarely pay."),
 ('4×4×4', "49 by Strassen twice; " + a('47 over GF(2)', ALPHATENSOR) + " (AlphaTensor 2022); " + a('48 over ℂ', ALPHAEVOLVE) + " (AlphaEvolve 2025); " + a('48 over the rationals', DPS48) + " (Dumas, Pernet, Sedoglavic 2025), exponent " + f"{S48['exponent']:.4f}" + "; GF(2)'s 47 gives " + f"{S47['exponent']:.4f}" + " but only in characteristic 2."),
 ('5×5×5', "93 (" + a('Moosbauer and Poole', FLIPS_SYM) + " 2025, with symmetric flip graphs); exponent 2.816."),
 ('6×6×6', "153 (Moosbauer and Poole 2025); exponent 2.808, a hair above Strassen."),
 ('3×3×6', "40 over the rationals (" + a('Smirnov', SMIRNOV) + " 2013): exponent 2.774, the best of any format up to 16 in " + a('Perminov\'s table', PERMINOV_GH) + "."),
 ('4×4×10', a('115', PERMINOV) + " (Perminov 2026, flip graphs): exponent 2.805, below Strassen for that shape."),
 ('16×16×16', "2,228 over the rationals in the same table: exponent 2.780.")])

essay('Searching by machine', 'SEARCH', [
 "The search for small schemes is a search for low-rank decompositions of a fixed integer tensor, and it has become a benchmark for automated discovery. <b>AlphaTensor</b> (" + a('Fawzi and coauthors', ALPHATENSOR) + ", Nature 2022) cast it as a single-player game, TensorGame, in which each move subtracts a rank-one term and the reward is reaching zero in few moves; trained with the AlphaZero recipe, it found 47 multiplications for 4×4 over GF(2), the first improvement on Strassen-squared for that format in fifty years, and many rectangular schemes. It also searched for schemes that ran fastest on a given GPU or TPU rather than with fewest products, and reported 10 to 20 percent speedups on large matrices for those specific devices. The " + a('released factorizations', ALPHATENSOR_GH) + " verify in our demonstration, and the 4×4:47 scheme fails over the integers, as expected.",
 "Within weeks, " + a('Kauers and Moosbauer', FLIPS) + " showed that much simpler means did as well. Their <b>flip graph</b> has schemes as vertices; a flip takes two rank-one terms sharing a factor, " + tex(r"a\otimes b\otimes c+a\otimes b'\otimes c'") + ", and rewrites them as " + tex(r"a\otimes(b+b')\otimes c+a\otimes b'\otimes(c'-c)") + ", which preserves the sum; a reduction merges two terms that share two factors, lowering the rank by one. Random walks on this graph, starting from the standard algorithm, rediscovered the known results and improved 5×5 and 4×4×5. Symmetric flip graphs (" + a('Moosbauer and Poole', FLIPS_SYM) + ", 2025) then reached 93 for 5×5 and 153 for 6×6 over arbitrary fields, and " + a('Perminov\'s open-source framework', PERMINOV) + " (2026) improved 79 formats with walks restricted to coefficients in {−1, 0, 1}, which are cheaper to execute.",
 "Then came language-model search. " + a('AlphaEvolve', ALPHAEVOLVE) + " (2025) evolved programs that run gradient-based searches, and found 48 for 4×4 over the complex numbers; Dumas, Pernet and Sedoglavic used the scheme's symmetry group to project it onto the " + a('rationals', DPS48) + " and later produced a " + a('more accurate variant', DPS48_ACC) + ". In 2026 the lower-bound side joined: a September preprint credits GPT-6 with " + a('new lower bounds', GPT6_LB) + " on the rank of n×2 by 2×m products that match the Hopcroft–Kerr upper bound for n = 3 and m ≤ 6. Dozens of public repositories now post claimed records, which " + a('Perminov\'s repository', PERMINOV_GH) + " and the " + a('Lille catalog', FMM) + " collect and check; a scheme is a finite certificate, so any claim can be verified in seconds, as ours were."])

table('Demonstration: verifying schemes', ['Scheme', 'Format', 'Rank', 'Exponent', 'Ring', 'Verified'], [
 [s['name'], s['format'].replace('x', '×'), s['rank'], f"{s['exponent']:.4f}", s['ring'], 'yes' if s['verified'] else 'no'] for s in D['schemes']['schemes']],
 "Each scheme was checked exactly against the Brent equations, " + tex(r'\sum_t u_t\otimes v_t\otimes w_t=\langle n,m,p\rangle') + ", entry by entry: with integers for the integer schemes, with exact fractions for the 4×4:48 scheme (coefficients ±1, ±1/2, ±1/4, ±1/8, taken from the Lille catalog), and modulo 2 for AlphaTensor's 4×4:47, which " + ("also" if 'True' in S47['note'] else "does not") + " hold over the integers. Laderman's scheme is from Perminov's repository; the integer 3×3:23 and 4×4:47 schemes from AlphaTensor's released files.")

FL33_steps = sorted(r['steps'] for r in FL33)
def jn(xs, f='{:,}'): return ', '.join(f.format(x) for x in xs)
image('Demonstration: flip-graph walks', 'flips', 220, "Rank (vertical) against flips taken (horizontal, logarithmic) for random walks on the flip graph over GF(2), each starting from the standard algorithm (rank n³) and reducing whenever two terms share two factors. Dim staircases: 2×2 walks, which reached 7 after " + jn([r['steps'] for r in FL22]) + f" flips (median over 60 further walks {st.median(ST22):.0f}, maximum {max(ST22):,}). Bright: 3×3 walks, which reached Laderman's 23 after " + jn(FL33_steps) + " flips, in under a second each; two longer walks aimed at 22 ran " + jn([r['steps'] for r in FL33x]) + f" flips without going below {min(r['final_rank'] for r in FL33x)}. Mid gray: two 4×4 walks of " + jn([r['seconds'] for r in FL44], '{:.0f}') + " seconds from rank 64, which ended at " + jn([r['final_rank'] for r in FL44], '{}') + ", short of the 47 known over GF(2). Every final scheme was rechecked against the tensor. Our walk is a minimal Python version: no plateau heuristics beyond splitting a term when no flip is available, and no restarts.")
