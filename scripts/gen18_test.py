# Part 12 of article 1.06, run from gen18.py via exec(): our three experiments. Numbers from search_data.json.
PR = SD['probe']['rows']; EM = [r for r in SD['embed']['rows']]; GC = SD['graph']['curves']
fit = lambda dd: -10.5322 + 4.0309 * dd + 0.0520 * dd ** 2 + 0.0037 * dd ** 3
f1 = lambda x: f'{x:.1f}'
cross = next((r for r in PR if r['funnel_last'] < r['uniform_last']), None)
last = PR[-1]
def frac_at(curve, target):
    for p in curve:
        if p['recall'] >= target: return p['frac']
    return None
NAMES = {'low4': '4 intrinsic dimensions in 128', 'iid16': '16 independent dimensions', 'iid128': '128 independent dimensions'}

opener(12, 'Our test', 'OUR|TEST', 'Probes, vectors and graphs on a laptop.')
essay('Three experiments', 'EXPERIMENTS', [
 f"We ran three small experiments to see some of these limits directly. The first simulates open addressing. We filled a table of {n0(SD['probe']['n'])} slots to a fraction 1 − δ, for δ from 1/2 to 1/1024, with uniform probing and with a simplified version of funnel hashing that follows the structure of Farach-Colton, Krapivin and Kuszmaul's construction: levels shrinking by a factor of 3/4, buckets of 2 log₂ δ⁻¹ slots, 4 log₂ δ⁻¹ + 10 levels, and a small overflow array. We counted the probes for the last insertions, those made when the table was within 10% of δ of its final load.",
 "The second repeats Weller and colleagues' free-embedding test. For each dimension d we created n document vectors and one query vector for every pair of documents, and optimized all of them directly, with no language model involved, so that each query's two highest-scoring documents were exactly its pair. We increased n until the optimization failed, and recorded the largest n that succeeded. Unlike Weller and colleagues we normalized the vectors, as most embedding systems do.",
 f"The third builds a graph index. We generated {n0(SD['graph']['n'])} points of three kinds, Gaussian data in 4 dimensions rotated into 128, independent Gaussian data in 16 dimensions and in 128, joined each point to its {SD['graph']['k']} nearest neighbors in both directions, and ran greedy beam search for {SD['graph']['queries']} fresh queries from a fixed entry point, widening the beam from 10 to 640. We measured recall of the true 10 nearest neighbors against the share of points whose distance was computed."],
 "Script: search18.py, in the article's source. Pure Python and PyTorch on a laptop, under half an hour in total. The funnel simulation is simplified: the paper's overflow array is more elaborate, and the bounds it proves are for its exact construction.")
table('Probes for the last insertions', ['Empty fraction δ', 'Uniform', 'Funnel', 'Uniform worst', 'Funnel worst'],
 [[f'1/{round(1 / r["delta"])}', f1(r['uniform_last']), f1(r['funnel_last']), n0(r['uniform_max']), n0(r['funnel_max'])] for r in PR],
 'Average and maximum probes for the final insertions. Uniform probing should take about 1/δ on average; funnel hashing O(log² δ⁻¹).')
essay('What the probes show', 'PROBECOUNTS', [
 f"Uniform probing behaves as theory says: the last insertions cost about 1/δ probes, {f1(last['uniform_last'])} on average at δ = 1/1024, with a worst case of {n0(last['uniform_max'])}. Funnel hashing's cost grows much more slowly, from {f1(PR[0]['funnel_last'])} at δ = 1/2 to {f1(last['funnel_last'])} at δ = 1/1024, roughly like the square of log δ⁻¹ that the paper proves.",
 (f"But its constants are large. Funnel hashing is worse than uniform probing until the table is very full: it first wins at δ = 1/{round(1 / cross['delta'])}, a table {100 * (1 - cross['delta']):.1f}% full. " if cross else "In our range funnel hashing never overtook uniform probing on average; its advantage is asymptotic. ") + f"Its worst case improves earlier and by more: at δ = 1/1024 the worst insertion took {n0(last['funnel_max'])} probes against {n0(last['uniform_max'])}.",
 "This is the usual shape of a theoretical breakthrough in data structures. The result changes how cost grows, and the growth eventually dominates, but the crossover can lie beyond the loads most systems use. Tables that must run nearly full, such as filters and caches with fixed memory, are where the new bounds matter first."])
EMr = [r for r in EM if r['max_n']]
table('Documents a vector can hold', ['Dimension d', 'Our largest n', 'Weller et al. fit', 'Pairs represented'],
 [[str(r['d']), str(r['max_n']) if r['max_n'] else '—', f"{fit(r['d']):.0f}", n0(r['max_n'] * (r['max_n'] - 1) // 2) if r['max_n'] else '0'] for r in EM],
 'Largest number of documents for which every pair can be made the exact top two of some query, with free normalized vectors. Weller and colleagues\' fitted cubic is shown at the same dimensions for comparison.')
big = max(EMr, key=lambda r: r['d'])
essay('What the vectors show', 'CAPACITY', [
 f"The limit is real: for every dimension there is a number of documents beyond which some pairs cannot be returned together, however the vectors are arranged. In 2 and 3 dimensions, with normalized vectors, even {EM[0]['first_fail']} and {EM[1]['first_fail']} documents were too many. At d = 4 we found the same capacity as Weller and colleagues, 10 documents.",
 f"Above that our numbers are higher than their fitted curve: {big['max_n']} documents at d = {big['d']}, against about {fit(big['d']):.0f} from their fit. The critical n depends on how hard the optimizer tries, and our optimizer found arrangements theirs did not. Their extrapolations, 4 million documents at 1,024 dimensions, are therefore conservative: the geometric limit lies further out than their curve suggests.",
 "That supports the reading of the 2026 rebuttal. The dimension bound exists, but in realistic settings it is not what binds first. Real embedders fail on LIMIT long before geometry forces them to, because they are trained for similarity, not for representing arbitrary combinations, and that is a learning problem, not a capacity one."])
rows = []
for k, curve in GC.items():
    f90, f99 = frac_at(curve, .9), frac_at(curve, .99)
    rows.append([NAMES.get(k, k), pc(curve[0]['recall']), pc(curve[-1]['recall']), (f'{100 * f90:.1f}%' if f90 else 'not reached'), (f'{100 * f99:.1f}%' if f99 else 'not reached')])
table('Greedy graph search', ['Data', 'Recall, beam 10', 'Recall, beam 640', 'Examined for 90%', 'Examined for 99%'], rows,
 'Recall of the true 10 nearest neighbors, and the share of the points whose distance had to be computed to reach 90% and 99% recall.')
lo, hi_ = GC.get('low4'), GC.get('iid128')
essay('What the graphs show', 'GRAPHS', [
 f"The same algorithm on the same kind of graph behaves completely differently depending on the data. On points with 4 intrinsic dimensions, greedy search reached {pc(lo[-1]['recall'])} recall with the widest beam" + (f" and 90% recall after examining {100 * frac_at(lo, .9):.1f}% of the points." if frac_at(lo, .9) else "."),
 f"On 128 independent dimensions the widest beam reached {pc(hi_[-1]['recall'])} recall after examining {pc(hi_[-1]['frac'])} of the points. Independent Gaussian data in high dimension is close to the worst case of Part 7: distances concentrate, every point is about equally far from every other, and a neighbor graph carries little information about where to go.",
 "Real embeddings sit between these cases, nearer the first. That is why graph indexes work in practice despite the linear-time worst cases of Indyk and Xu and the degree lower bounds of Diwan and colleagues: the guarantees fail on data that has no structure, and the data people search almost always has some."])
essay('What it means', 'LESSONS', [
 "Each experiment shows the same thing from a different side. A bound describes how cost grows in a model, and whether it matters depends on where the actual workload sits on that curve. Funnel hashing wins only very near full; the embedding limit binds later than its authors' curve suggests; graph search is cheap on structured data and nearly exhaustive on unstructured data.",
 "That is not an argument against theory. The bounds tell you where to look: at very high load, at very large collections, at data without structure. They also tell you what cannot be fixed by engineering, and what can. No amount of tuning makes greedy search fast on independent high-dimensional data; a better optimizer does raise the capacity of a fixed dimension.",
 "The experiments are small, and their numbers are illustrations, not measurements of production systems. Each ran in minutes on a laptop. The results that matter are the shapes: 1/δ against log² δ⁻¹, a capacity that grows with dimension, and recall curves that depend on the data far more than on the algorithm."])
