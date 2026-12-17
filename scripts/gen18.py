# Article 1.06: limits of search. New upper and lower bounds for search in data structures and algorithms since 2024.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
SD = json.load(open(f'{ROOT}/scripts/search_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'

essay('A note before we start', 'A NOTE', [
 "Search is the oldest problem in computing and the one most of its machinery exists to serve. Hash tables, search trees, shortest-path algorithms, string indexes and vector databases are all answers to one question: given a large collection, how quickly can we find what we want in it? For each of these structures there is a known way to do it, a known lower bound on how fast it can be done, and usually a gap between them.",
 "Since 2024 an unusual number of those gaps have closed or moved. A forty-year-old conjecture about hash tables was disproved. Dijkstra's algorithm was proved optimal in one sense and beaten in another. Two of the three central hypotheses of fine-grained complexity were refuted in October 2026, by an algorithm that its authors say an AI model found. Meanwhile vector search, the search behind retrieval-augmented AI, acquired its own theory of limits: graph indexes that can take linear time, embeddings that cannot represent every answer, quantizers at the information-theoretic floor.",
 "This article goes through these results with their actual statements, models and bounds. We also ran three small experiments of our own, on hash-table probes, embedding capacity and graph search."],
 "Bounds are stated in the model the paper uses: word RAM, comparison–addition, cell probe, or I/O. Preprints from 2026 are marked as such; several of the most important results here have not yet been peer reviewed. arXiv identifiers were checked against arXiv and DOIs against Crossref.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Upper bounds, lower bounds, and the gap between them.')
lines('Three years of limits', [
 ('2024', 'Elastic and funnel hashing disprove Yao\'s 1985 conjecture. Rainbow hashing proves tight bounds for classical open addressing.'),
 ('2024', 'Dijkstra\'s algorithm is shown universally optimal for ordering vertices by distance. Navigable graphs are shown to need degree near √n.'),
 ('2024', 'RaBitQ quantizes vectors to one bit per dimension with error matching the lower bound.'),
 ('2025', 'Duan and colleagues break the sorting barrier for directed shortest paths. Weller and colleagues prove limits on embedding retrieval.'),
 ('2025', 'Hash tables reach constant time when 100% full. Sparsest navigable graphs are shown as hard as Set Cover.'),
 ('2026', 'Quadratic probing is analyzed after 58 years. Suffix-array queries get their first unconditional lower bound.'),
 ('Oct 2026', 'The 3SUM and APSP hypotheses are refuted; the paper credits Claude with the algorithm.')])
essay('Three kinds of limit', 'BOUNDARIES', [
 "A limit on search can be unconditional, conditional or empirical. Unconditional lower bounds are proofs that no algorithm in a given model can do better: Ω(n log n) comparisons for sorting, Ω(√N) queries for quantum unstructured search, the cell-probe bounds for predecessor search. They are rare and precious, because proving that something cannot be done requires reasoning about every possible algorithm.",
 "Conditional lower bounds assume a hypothesis and derive consequences. Fine-grained complexity built a web of them in the 2010s on three hypotheses: the Strong Exponential Time Hypothesis (SETH), which says satisfiability needs about 2ⁿ time; 3SUM, which says finding three numbers that sum to zero needs about n² time; and APSP, which says all-pairs shortest paths needs about n³. Edit distance, nearest neighbors, dynamic graphs and dozens of other problems were shown hard if these were true. Their value depends on the hypotheses, and in 2026 two of the three fell.",
 "Empirical limits are what systems hit in practice: memory bandwidth, cache misses, the recall a vector index reaches at a given latency. They often matter more than asymptotic bounds, and they are where theory and engineering meet. A recurring theme of this article is that results in one kind of limit are now being explained by results in another."])
essay('Models of computation', 'COMPUTATION', [
 "A bound means nothing without its model. In the comparison model an algorithm learns about its input only by comparing elements, which gives sorting its Ω(n log n) bound. In the comparison–addition model, used for shortest paths with real weights, an algorithm may also add. In the word RAM it can do arithmetic and indexing on machine words of w bits, which allows integer sorting and hashing to beat comparison bounds.",
 "The cell-probe model counts only memory accesses and gives computation away for free. It is the model for data-structure lower bounds: a structure of S cells of w bits answers a query by probing t cells, and a lower bound says t must be large if S is small. Because it ignores computation, a cell-probe lower bound applies to every real implementation. The external-memory model counts transfers of blocks of B items between a fast memory of size M and a slow one, and is the model for databases and disks.",
 "Several of the results in this article are surprising only because they change the model. Dijkstra's algorithm is optimal for producing vertices in sorted order of distance, and beatable for producing the distances. Learned indexes beat Ω(log n) by assuming something about the distribution of keys. Hash tables escape a lower bound by being non-oblivious. Reading which model a result is in is most of reading the result."])
table('Where things stand', ['Problem', 'Classic bound', 'New result', 'Status'], [
 ['Open addressing, worst probe', 'Θ(1/δ) uniform', 'O(log² δ⁻¹) greedy, tight', 'Settled 2024'],
 ['Classical hash table ops', '—', 'Θ(log log ε⁻¹), tight', 'Settled 2024'],
 ['Directed SSSP, real weights', 'O(m + n log n)', 'O(m √(log n log log n))', 'Open below'],
 ['Negative-weight SSSP, reals', 'O(mn)', 'Õ(mn^0.72); n^(2+o(1)) dense', 'Moving'],
 ['3SUM', 'n^(2−o(1)) conjectured', 'O(n^1.9992), then n^1.9945', 'Refuted 2026'],
 ['APSP', 'n^(3−o(1)) conjectured', 'O(n^2.9995), then n^2.9945', 'Refuted 2026'],
 ['Approx. nearest neighbor', 'LSH ρ = 1/(2c²−1)', 'Tight for hashing; SETH walls', 'Settled in model'],
 ['Navigable graph degree', '—', 'Ω(n^(1/2−o(1))) in O(log n) dims', 'Settled 2024'],
 ['Vector quantization error', '—', 'O(1/√D) at D bits, tight', 'Settled 2024'],
 ['Suffix array in O(n) bits', 'Open since 2000', 'No O(1) query', 'Settled 2026']],
 'Sources in Parts 2 to 10. δ and ε are the fraction of empty slots; c is the approximation factor; ρ the query exponent.')

# Part 2
opener(2, 'Hash tables', 'HASH|TABLES', 'A forty-year-old conjecture falls, and the frontier is mapped.')
essay('Yao\'s conjecture', 'UNIFORM', [
 "An open-addressed hash table stores keys directly in an array. To insert a key, it probes a sequence of slots determined by the key's hash, h₁(x), h₂(x), …, and puts the key in the first empty one. A query follows the same sequence. If the table is filled to a fraction 1 − δ, how many probes does this take? With uniform probing, where each key's sequence is a random permutation of the slots, an insertion into a table with a fraction δ empty takes about 1/δ probes on average, since each probe finds an empty slot with probability about δ.",
 "In 1985 Andrew Yao proved that " + a('uniform hashing is optimal', '10.1145/3828.3836') + " for amortized expected search cost among schemes that never move a key once placed. He also conjectured that its worst-case expected cost, Θ(1/δ) for the last insertions into a nearly full table, was optimal for greedy schemes, those that put each key in the first free slot of its sequence. The conjecture stood for almost forty years and shaped how people thought about full hash tables.",
 "Martín Farach-Colton, Andrew Krapivin and William Kuszmaul disproved it in " + a('Optimal Bounds for Open Addressing Without Reordering', '2501.02305') + " (FOCS 2024). The abstract states it plainly: “Along the way, we disprove the central conjecture left by Yao in his seminal paper ‘Uniform Hashing is Optimal’.”"])
essay('Elastic and funnel hashing', 'FUNNELS', [
 "In outline, funnel hashing, the greedy scheme, splits the array into levels A₁, A₂, … of geometrically decreasing size, each divided into buckets of β = Θ(log δ⁻¹) slots. A key tries one random bucket in A₁; if it has a free slot the key goes there, otherwise it tries one random bucket in A₂, and so on, with a small special array at the end. A key passes through at most Θ(log δ⁻¹) levels and scans Θ(log δ⁻¹) slots in each, so its worst-case expected probe count is " + a('O(log² δ⁻¹)', '10.1109/FOCS61266.2024.00045') + ", against Θ(1/δ) for uniform probing. The paper proves a matching Ω(log² δ⁻¹) lower bound for greedy schemes.",
 "Elastic hashing gives up greediness. A key may skip a free slot early in its sequence if the region it is in is filling up, and take one further on. By spreading insertions across regions in batches, it reaches O(1) amortized expected probes and O(log δ⁻¹) worst-case expected probes, also with matching lower bounds. Neither scheme moves keys after insertion; both beat the bound Yao conjectured.",
 "The probes are not free. Funnel hashing's constants are large, and Part 12 shows that in our simulation it does worse than uniform probing on average until the table is " + next((f"{100 * (1 - r['delta']):.1f}%" for r in SD['probe']['rows'] if r['funnel_last'] < r['uniform_last']), 'very') + " full. The result is a statement about how cost grows as δ shrinks, and it matters for structures that must run nearly full, such as caches and filters."])
image('Probes in a nearly full table', 'probes', 480, 'Our simulation (Part 12): the average number of probes for the final insertions into a table of a million slots, as the fraction of empty slots δ falls from 1/2 (left) to 1/1024 (right), on logarithmic axes. Uniform probing (bright) grows like 1/δ; our simplified funnel hashing (outlined) grows like log² δ⁻¹ and crosses below it.', 'threshold')
essay('Tight bounds everywhere', 'RAINBOWS', [
 "The same group mapped the rest of the frontier. Michael Bender, William Kuszmaul and Renfei Zhou's " + a('rainbow hashing', '2409.11280') + " (FOCS 2024) supports load 1 − ε with O(1) expected-time queries and O(log log ε⁻¹) insertions and deletions, and they prove that “any classical open-addressed hash table that supports load factor 1 − ε must incur Ω(log log ε⁻¹) expected time per operation.” Classical here means oblivious: the probe sequence depends only on the key.",
 "Non-oblivious tables escape the bound. In " + a('Optimal Non-Oblivious Open Addressing', '2503.13628') + " (STOC 2025) the same authors build an open-addressed table that “supports constant-time operations even when the hash table is entirely full,” using only an array and O(1) hash functions. Krapivin and Kuszmaul's " + a('braided cuckoo hashing', '2610.33229') + " (to appear at SODA 2027) gives worst-case O(log ε⁻¹) time for every operation with high probability, “an exponential improvement on insertion/deletion time over previous constructions.”",
 "Even the oldest schemes got their analysis. Quadratic probing, from 1968, had no bound of any form until Yang Hu and colleagues proved in 2026 that insertions take " + a('ε^−(1+o(1))', '2608.28512') + " expected time: “even proving a bound of the form f(ε⁻¹) for any function f has remained open.” Kuszmaul analyzed " + a('Brent\'s 1968 method', '2608.00762') + " and found O(1) expected query time for a random present key even at 100% load."])
essay('Linear probing', 'CLUSTERING', [
 "Linear probing, which scans consecutive slots, is the fastest scheme in practice because consecutive slots share cache lines. Its weakness is primary clustering: occupied runs merge and grow, and Knuth showed in 1963 that an insertion at load 1 − 1/x costs Θ(x²). Bender, Bradley Kuszmaul and William Kuszmaul found in 2021 that with deletions the tombstones left behind have " + a('“an anti-clustering effect”', '2107.01250') + ", giving Õ(x) amortized cost at sustained high load.",
 "Mark Braverman and Kuszmaul settled the amortized insertion cost at maximum load 1 − 1/x as " + a('Θ(x log^1.5 x)', '2501.11582') + " (FOCS 2024). Krapivin, Kuszmaul and Yixuan Wang's " + a('interlinear probing', '2607.17494') + " (2026) lets insertions skip ahead, reaching O(x log x), and proves Ω(x √log x) for any stable strategy. With two hash functions and evictions, " + a('two-choice linear probing', '2610.00688') + " gets O(1) queries even when full.",
 "Probe counts are not the whole cost. Or Zamir's " + a('Locality in Open Addressing', '2607.16390') + " (2026) measures the distance from the first probed cell to the farthest one touched, which determines how many cache lines or pages a query spans. No non-reordering scheme achieves locality o(1/ε²) at every load simultaneously: “this quadratic locality scale is fundamental.” A scheme with few probes scattered across memory may be slower than one with many probes in a line."])
essay('The space frontier', 'POINTERS', [
 "Hash tables also trade time for space. Bender and colleagues showed in " + a('2022', '2111.00602') + " that with O(k) time per update and O(1) queries, a table can waste only O(log^(k) n) bits per key, the logarithm applied k times: “each time we increase insertion/deletion time by an additive constant, we reduce the wasted bits per key exponentially.” Tianxiao Li and colleagues proved the " + a('matching cell-probe lower bound', '2306.02253') + ".",
 "The key tool is the tiny pointer. Bender and colleagues showed that a pointer into an array at load 1 − 1/k need not take log n bits; it can take " + a('Θ(log log log n + log k)', '2111.12800') + " bits, or Θ(log k) on average for variable-size pointers, both optimal. Tiny pointers made the elastic and funnel constructions possible. An engineering paper in 2026 built " + a('tiny-pointer hash tables', '2607.28892') + " whose footprint is smaller than the raw keys, at 105.4% space efficiency.",
 "For static data the limit is nearly reached. Yang Hu and colleagues' " + a('optimal static dictionary', '2412.10655') + " (STOC 2025) uses the information-theoretic minimum plus n^ε bits and answers queries in worst-case constant time, closing a gap that Pătraşcu's 2008 succinct dictionaries had left."])
essay('Filters', 'FILTERS', [
 "A filter answers “is x in the set?” with a small false-positive rate ε and no false negatives, in less space than storing the set. A static filter needs n log ε⁻¹ bits, and good constructions get close. William Kuszmaul and Stefan Walzer proved in " + a('2024', '10.1145/3618260.3649649') + " that any dynamic filter, one that supports insertions, needs n log ε⁻¹ + Ω(n) bits: “We prove that this Θ(n)-bit gap is fundamental.” Being able to change costs a constant number of bits per key, forever.",
 "Retrieval, storing a value for each key without storing the keys, has a surprise. Kuszmaul and colleagues found a " + a('phase transition', '2410.10002') + " in incremental retrieval: as values get larger, the extra space drops from about n log log n bits, long believed optimal, to Θ(n). Practical filters kept improving in parallel: the " + a('prefix filter', '2203.17139') + ", " + a('InfiniFilter', '10.1145/3589285') + " and " + a('Aleph Filter', '2404.04703') + " for filters that grow without a fixed capacity, and " + a('Memento', '2408.05625') + " for range queries.",
 "What links these results is precision about what is being paid for. A filter that must accept insertions, a table that must stay oblivious, a scheme that must not move keys: each constraint has a price, and since 2024 most of those prices are known exactly."])

# Part 3
opener(3, 'Shortest paths', 'SHORTEST|PATHS', 'Dijkstra, optimal and beaten.')
essay('The sorting barrier', 'BARRIER', [
 "Dijkstra's algorithm of " + a('1959', '10.1007/BF01386390') + " finds shortest paths from one source in a graph with non-negative weights by repeatedly settling the closest unsettled vertex. With a Fibonacci heap it runs in " + a('O(m + n log n)', '10.1145/28869.28874') + ". The n log n term comes from the heap, and it looked like a barrier: Dijkstra's algorithm outputs vertices in order of distance, which is a sort, and sorting n numbers by comparison takes Ω(n log n).",
 "For integer weights on a word RAM the barrier was broken long ago: Mikkel Thorup gave a " + a('linear-time', '10.1145/316542.316548') + " algorithm for undirected graphs in 1999. For real weights in the comparison–addition model it stood. In 2023 Ran Duan, Jiayi Mao, Xinkai Shu and Longhui Yin broke it for " + a('undirected graphs', '2307.04139') + " with a randomized O(m √(log n · log log n)) algorithm.",
 "In 2025 Duan, Mao, Xiao Mao, Shu and Yin broke it for directed graphs, deterministically, in " + a('O(m log^(2/3) n)', '2504.17033') + ": “This is the first result to break the O(m + n log n) time bound of Dijkstra's algorithm on sparse graphs, showing that Dijkstra's algorithm is not optimal for SSSP.”"])
essay('How it works', 'FRONTIER', [
 "The idea is to avoid sorting the whole frontier. Dijkstra keeps every discovered vertex in a heap and pulls out the minimum each time, which pays log n per vertex for an order the problem does not require. Duan and colleagues combine Dijkstra with Bellman–Ford, which relaxes every edge repeatedly without any order. They work by recursive divide and conquer on distance ranges: within a range, run a few rounds of Bellman–Ford from the current frontier to find which vertices have shortest paths through few frontier vertices.",
 "Those few “pivots” are the only vertices that need careful handling; the rest are settled by the Bellman–Ford rounds. The frontier that must be kept in sorted order shrinks at each level of the recursion, and a data structure that supports partial sorting handles what remains. The result is that the algorithm never sorts more than it must.",
 "The bound has already moved. In February 2026 Duan, Mao, Shu and Yin reached " + a('O(m √(log n · log log n))', '2602.07868') + " for directed graphs, matching their undirected bound; in September Avi Kadria and Liam Roditty " + a('improved the undirected case', '2609.15247') + " by a further (log log n / log log log n)^(1/4). Whether O(m) is possible for real weights is open. A cautionary note: a claimed Õ(m√n) breakthrough by another author was " + a('refuted', '2508.04872') + " in 2025 with an instance on which it takes Ω(mn)."])
essay('Universal optimality', 'UNIVERSAL', [
 "In the same period Dijkstra's algorithm was proved optimal. Bernhard Haeupler, Richard Hladík, Václav Rozhoň, Robert Tarjan and Jakub Tětek showed in " + a('Universal Optimality of Dijkstra via Beyond-Worst-Case Heaps', '2311.11793') + " (FOCS 2024) that Dijkstra's algorithm with a heap that has the working-set property, where removing an item costs the logarithm of the number of items inserted after it, is universally optimal: “if implemented with a sufficiently efficient heap, is universally optimal in its running time.”",
 "Universal optimality is stronger than worst-case optimality. It says that for every fixed graph, taking the worst case only over the edge weights, no algorithm does better by more than a constant factor. An algorithm that is worst-case optimal might still be beaten on every particular graph by one tuned to it; a universally optimal one cannot be.",
 "The two results do not conflict, because they are about different problems. Haeupler and colleagues' problem is to output the vertices in order of distance, which contains sorting. Duan and colleagues compute the distances without ordering them. Both are true: Dijkstra is the best possible algorithm for a problem slightly harder than the one people usually need it for. " + a('Simpler proofs', '2504.17327') + " and a " + a('pointer-machine version', '2604.24134') + " followed."])
essay('Meeting in the middle', 'BIDIRECTIONAL', [
 "Practical route planners search from both ends at once. Haeupler and colleagues showed in 2025 that a carefully implemented bidirectional Dijkstra is " + a('instance-optimal', '2410.14638') + " on weighted multigraphs in the number of edges it examines: “no correct algorithm can outperform our implementation of bidirectional search on any single instance by more than a constant factor.” Bidirectional breadth-first search is instance-optimal up to a factor of the maximum degree, and that factor cannot be removed.",
 "Instance optimality is stronger still: it compares against the best algorithm for each individual input, not just each graph. Christian Bertram and colleagues answered the question for " + a('simple graphs', '2608.24380') + " in 2026, finding that whether it holds depends on what the algorithm is allowed to know about the order of edges.",
 "Together the three results form an unusually complete picture of single-source search. Dijkstra's ordering is optimal for every graph; the distances themselves can be found faster; and searching from both ends is optimal for every input. What remains is the size of the gap between m log^(1/2) n and m."])
essay('Negative weights', 'NEGATIVE', [
 "With negative edge weights Dijkstra fails, and the classic answer is Bellman–Ford, O(mn), from the 1950s. For integer weights Aaron Bernstein, Danupon Nanongkai and Christian Wulff-Nilsen broke it in " + a('2022', '2203.03456') + " with a near-linear O(m log⁸ n log W) algorithm: “This essentially resolves the classic negative-weight SSSP problem.” Karl Bringmann, Alejandro Cassis and Nick Fischer made it " + a('faster', '2304.05279') + ", and in 2025–26 Jason Li and, independently, Haeupler, Yonggang Jiang and Thatchaphol Saranurak made it " + a('deterministic', '2511.07859') + ".",
 "For real weights the progress is slower and more striking. Jeremy Fineman's " + a('Õ(mn^(8/9))', '2311.02520') + " (STOC 2024) was “the first asymptotic improvement over the classic O(mn)-time algorithm variously attributed to Shimbel, Bellman, Ford, and Moore.” Yufan Huang, Peter Jin and Kent Quanrud reached " + a('Õ(mn^(4/5))', '2407.04872') + " and then " + a('Õ(mn^(3/4) + m^(4/5) n)', '2506.00428') + ", and Quanrud and Navid Tajkhorshid " + a('Õ(mn^(√3−1))', '2511.18253') + ", below mn^0.7321.",
 "For dense graphs Sanjeev Khanna and Junkai Song gave an " + a('n^(2+o(1))', '2602.16638') + " algorithm in February 2026, almost linear in the input size. Whether sparse graphs with real negative weights can be done in near-linear time is the main open question."])
# Parts 4-11
exec(open(f'{ROOT}/scripts/gen18b.py').read())
# Part 12: our test
exec(open(f'{ROOT}/scripts/gen18_test.py').read())

# Part 13
opener(13, 'What is left', 'WHAT IS|LEFT', 'Open problems, a glossary and a reading list.')
lines('Open problems', [
 ('Shortest paths', 'Is O(m) possible for directed SSSP with real weights? Near-linear for real negative weights on sparse graphs?'),
 ('Fine-grained', 'How far below n² and n³ do 3SUM and APSP go? Do the October 2026 claims against ETH and SETH survive review, and does the Orthogonal Vectors hypothesis?'),
 ('Cell probe', 'Unconditional lower bounds for nearest neighbor search are still about logarithmic. Can they be made polynomial?'),
 ('Graph indexes', 'Which real data has the structure that makes greedy search fast, and can an index certify it?'),
 ('Embeddings', 'How many dimensions do real retrieval tasks need, and what replaces a single vector when they need more?'),
 ('Hardware', 'What are the right models for search on GPUs, where bandwidth rather than comparisons sets the cost?'),
 ('Proof', 'How should results found by AI systems be checked, credited and reviewed?')])
essay('The shape of the limits', 'SUMMARY', [
 "The three years covered here changed the map of search in a particular way. In the oldest structures, hash tables, dictionaries and filters, the frontier is now mostly known exactly: tight bounds, in clear models, for nearly every combination of time, space and load. The surprises came from questioning models that had been taken for granted, greediness, obliviousness, the need to sort.",
 "In graph search the barrier that looked fundamental, sorting, turned out to belong to a slightly different problem, and the true limit is open. In fine-grained complexity, the conditional limits that organized a decade of research proved weaker than believed, at least two of them; the edit-distance and nearest-neighbor walls stand on the Orthogonal Vectors hypothesis, which still stands, while SETH itself was claimed refuted in late October.",
 "In vector search, the field closest to current AI, the theory arrived late and mostly as limits: graph indexes without worst-case guarantees, sparse navigable graphs that cannot exist, embeddings that cannot represent every answer. The systems work anyway, because real data is not worst case. Understanding why is the main open problem of the area, and the one most likely to change how the next generation of retrieval systems is built."])
shout('Closing', 'SEARCH|BOUNDS', loud=True)
lines('Glossary', [
 ('Load factor', 'Fraction of slots occupied; 1 − δ or 1 − ε in this article.'), ('Probe', 'One look at a slot of a hash table.'),
 ('Greedy', 'An open-addressing scheme that places a key in the first free slot of its sequence.'), ('Oblivious', 'Probe sequence depends only on the key, not on the table\'s contents.'),
 ('SSSP', 'Single-source shortest paths.'), ('Universal optimality', 'Optimal on every fixed graph, worst case over the weights.'),
 ('SETH', 'Strong Exponential Time Hypothesis: k-SAT needs about 2ⁿ time as k grows.'), ('3SUM, APSP', 'Hypotheses that these need n² and n³ time; refuted in 2026.'),
 ('Cell-probe model', 'Counts memory accesses only; lower bounds apply to every implementation.'), ('LSH', 'Locality-sensitive hashing: similar items collide more often.'),
 ('Navigable graph', 'A graph in which greedy routing reaches each point\'s nearest neighbor.'), ('Recall@k', 'Fraction of the true k nearest neighbors that a search returns.'),
 ('Sign-rank', 'The smallest dimension in which a sign pattern is realized by inner products.'), ('Grover search', 'Quantum unstructured search in O(√N) queries.')])
lines('Reading list: algorithms', [
 ('Hashing', a('Elastic and funnel hashing', '2501.02305') + '. ' + a('Rainbow hashing', '2409.11280') + '. ' + a('Non-oblivious', '2503.13628') + '. ' + a('Tiny pointers', '2111.12800') + '. ' + a('Dynamic filters', '10.1145/3618260.3649649')),
 ('Paths', a('Sorting barrier', '2504.17033') + '. ' + a('Universal optimality', '2311.11793') + '. ' + a('Bidirectional', '2410.14638') + '. ' + a('Negative reals', '2311.02520') + '. ' + a('Negative integers', '2203.03456')),
 ('Complexity', a('3SUM and APSP', '2610.06783') + '. ' + a('3SUM made simpler', '2610.42012') + '. ' + a('Edit distance', '1412.0348') + '. ' + a('Furthest pair', '2606.25887')),
 ('Strings', a('r-index', '1705.10382') + '. ' + a('Suffix array lower bound', '2608.19172') + '. ' + a('Sublinear LZ77', '2409.12146'))])
lines('Reading list: vectors', [
 ('Theory', a('Data-dependent LSH', '1501.01062') + '. ' + a('Time–space trade-offs', '1608.03580') + '. ' + a('ANN hardness', '1803.00904') + '. ' + a('JL optimality', '1609.02094')),
 ('Graphs', a('Worst-case ANN', '2310.19126') + '. ' + a('Navigable graphs', '2405.18680') + '. ' + a('Hubs', '2412.01940') + '. ' + a('Sparse navigable graphs', '2507.14060')),
 ('Compression', a('RaBitQ', '2405.12497') + '. ' + a('Extended RaBitQ', '2409.09913') + '. ' + a('TurboQuant', '2504.19874')),
 ('Retrieval', a('Embedding limits', '2508.21038') + '. ' + a('Rebuttal', '2603.29519') + '. ' + a('BRIGHT', '2407.12883') + '. ' + a('BEIR', '2104.08663'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 1.06, November 9, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref. Several 2026 results are preprints and are marked as such.</dd>
    <dt>Data</dt><dd>Three experiments run locally in Python: hash-table probe counts, free-embedding capacity and greedy graph search (search18.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('1.06', 'November 9, 2026', 'New bounds for search algorithms', 'New limits of search since 2024: hash tables after Yao\'s conjecture, shortest paths past the sorting barrier, the refutation of 3SUM and APSP, string indexes, and the theory of vector search, from LSH and navigable graphs to quantization and embedding limits, with our own experiments',
 'Article 1.06 of bitfilter: new upper and lower bounds for search since 2024, in hashing, shortest paths, fine-grained complexity, strings and vector search.',
 'SEARCH|BOUNDS', 'A grid of cells, mostly dark, with a probe path wandering through it and stopping at a bright cell.', body)
os.makedirs(f'{ROOT}/issues/1/articles/06', exist_ok=True)
open(f'{ROOT}/issues/1/articles/06/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
