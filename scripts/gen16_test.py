# Part 10 of article 1.04, run from gen16.py via exec(): our journal count and language-model tests.
# Every number below is read from phil_data.json (phil16_data.py) and lm_data.json (lm16.py).
from collections import Counter
YRS = PD['years']; G, LG = PD['sets']['gen'], PD['sets']['lang']
gy = lambda k, y: G[k][str(y)]; ly = lambda k, y: LG[k][str(y)]
tot = lambda S, k, ys: sum(S[k][str(y)] for y in ys)
n_gen, n_lang = tot(G, 'all', YRS), tot(LG, 'all', YRS)
a_gen, a_lang = tot(G, 'abstract', YRS), tot(LG, 'abstract', YRS)
JC = Counter(t['journal'] for t in PD['llm_titles'])
lang_j = {'Linguistics and Philosophy', 'Mind & Language', 'Semantics and Pragmatics', 'Journal of Semantics', 'Natural Language Semantics'}
lang_llm = sum(v for k, v in JC.items() if k in lang_j)
lang_llm_abs = tot(LG, 'llm', [2023, 2024, 2025, 2026])
y26 = gy('llm', 2026), gy('abstract', 2026)
EARLY, LATE = [2016, 2017, 2018, 2019], [2023, 2024, 2025, 2026]
both = lambda k, ys: tot(G, k, ys) + tot(LG, k, ys)
sh = lambda k, ys: both(k, ys) / both('abstract', ys)
p2 = lambda x: f'{100 * x:.2f}%'

opener(10, 'Our test', 'OUR|TEST', 'What the journals published, and what small models know.')
essay('Counting the journals', 'COUNTING', [
 f"Claims that a field has been transformed are easy to make and hard to check. We downloaded the Crossref records of every article published from 2016 to November 9, 2026 in 22 journals: five specialist journals of semantics and the philosophy of language (Linguistics and Philosophy, Mind &amp; Language, Semantics and Pragmatics, Journal of Semantics, Natural Language Semantics) and 17 general philosophy journals, from Mind and Noûs to Synthese and Inquiry. After removing reviews, editorials and errata that left {n0(n_gen + n_lang)} papers, {n0(n_lang)} of them in the specialist journals.",
 f"For each paper we searched the title and, where Crossref has it, the abstract for terms marking a topic: “language model”, “LLM”, “ChatGPT” and “GPT-” for language models; “artificial intelligence” and its variants for AI in general; and a list of terms each for slurs, dogwhistles, propaganda, conceptual engineering, epistemic injustice, assertion, testimony, reference, conditionals, modals, generics, expressivism, metasemantics and implicature. We report each count as a share of the papers with an abstract.",
 f"The weakness is coverage. Only {n0(a_gen + a_lang)} of the papers, {pc((a_gen + a_lang) / (n_gen + n_lang))}, have an abstract in Crossref, and the share is lower before 2020 and differs by publisher: Synthese, the largest journal in the set, deposits almost none. The counts are a sample, not a census, and small numbers should be read as small."],
 "Script: phil16_data.py, in the article's source. Data from the Crossref REST API, downloaded November 9, 2026. A paper counts as having an abstract if Crossref holds more than 200 characters of one.")
image('Language models in the journals', 'journals', 240, f'Share of abstracts that mention language models, by year from 2016 (left) to 2026 (right). Solid bars: the 17 general journals. Outlined bars: the five specialist journals of language. Dashed lines at 1%, 2% and 3%. The general journals reach {pc(y26[0] / y26[1])} in 2026 ({y26[0]} of {y26[1]} abstracts); the specialist journals never pass a handful of papers.', 'threshold')
essay('Late, and elsewhere', 'ELSEWHERE', [
 f"Language models arrived in philosophy late. Before 2023 the general journals published {tot(G, 'llm', range(2016, 2023))} abstracts that mentioned them. The first title in our set to name one was in 2023; the count of such titles then went to {gy('t_llm', 2024)} in 2024, {gy('t_llm', 2025)} in 2025 and {gy('t_llm', 2026)} so far in 2026. In abstracts the share went from {gy('llm', 2024)} of {gy('abstract', 2024)} in 2024 to {y26[0]} of {y26[1]} in 2026, about one paper in {round(y26[1] / y26[0])}.",
 f"It also arrived somewhere other than expected. Of the {len(PD['llm_titles'])} papers we found on language models since 2023, {JC['Inquiry']} are in Inquiry and {JC['Topoi']} in Topoi, against {lang_llm} in the five specialist journals, all of those in Mind &amp; Language, which also publishes philosophy of mind. Linguistics and Philosophy, Semantics and Pragmatics, Journal of Semantics and Natural Language Semantics published, by our count, none. The debates of Parts 2 and 3 have taken place in the general journals, in Computational Linguistics and in Behavioral and Brain Sciences.",
 "The reason is not hard to see. The specialist journals publish semantic analyses of particular constructions in particular languages, and a language model is not a language. The general journals publish arguments about meaning, assertion and minds, where models are a new and urgent case. The philosophy of language has taken up the models as an object of its theories more than as a tool of its research, the reverse of what happened in linguistics."])
image('Topics, 2016 to 2026', 'topics', 260, 'Eight topics as a share of abstracts in all 22 journals, by year. From top left: language models, artificial intelligence, propaganda, slurs; from bottom left: conceptual engineering, epistemic injustice, assertion, reference. Each panel is scaled to its own maximum, so heights compare years, not topics. Bright bars are 2024 to 2026.', 'threshold')
TOPN = [('llm', 'Language models'), ('ai', 'Artificial intelligence'), ('propaganda', 'Propaganda'), ('injustice', 'Epistemic injustice'), ('engineering', 'Conceptual engineering'), ('slur', 'Slurs'),
        ('assertion', 'Assertion'), ('implicature', 'Implicature'), ('conditional', 'Conditionals'), ('reference', 'Reference'), ('testimony', 'Testimony'), ('modal', 'Modals')]
def ratio(k):
    e, l = sh(k, EARLY), sh(k, LATE)
    return 'new' if e == 0 else f'×{l / e:.1f}'
table('What grew', ['Topic', '2016–19', '2023–26', 'Change'], [[name, p2(sh(k, EARLY)), p2(sh(k, LATE)), ratio(k)] for k, name in TOPN],
 f"Share of abstracts in all 22 journals mentioning each topic: {n0(both('abstract', EARLY))} abstracts in 2016–19, {n0(both('abstract', LATE))} in 2023–26. Changes below about ×1.3 are within what differing abstract coverage could produce.")
essay('Two fields', 'TWO|FIELDS', [
 f"The table shows two fields. The applied, social and technological topics grew several times over: artificial intelligence from {p2(sh('ai', EARLY))} to {p2(sh('ai', LATE))} of abstracts, propaganda {ratio('propaganda')}, conceptual engineering {ratio('engineering')}, slurs {ratio('slur')}, epistemic injustice {ratio('injustice')}. Dogwhistles went from no abstracts to {both('dogwhistle', LATE)}. These are the subjects of Parts 3, 8 and 9.",
 f"The classical topics held steady. Reference ({p2(sh('reference', EARLY))} to {p2(sh('reference', LATE))}), conditionals, implicature and testimony barely moved, and modals fell slightly. Assertion grew, from {p2(sh('assertion', EARLY))} to {p2(sh('assertion', LATE))}, and some of that growth is the debate over whether models assert.",
 "Even in the general journals the new topics remain small. Language models appear in about one abstract in a hundred over 2023–26, and the core of the subject, reference, conditionals, modals and implicature together, is still several times larger. The change is real but it is at the edges: the field added subjects rather than abandoning its old ones."])

# Language-model tests (Pythia only; the training-checkpoint run was stopped before it finished)
M = LD['models']; PYM = list(M)
short = lambda m: m.split('/')[-1].replace('pythia-', 'Pythia ').replace('m', 'M').replace('b', 'B')
acc = lambda m, t: M[m][t]['acc']
NT = LD['n']
essay('Asking a model', 'COMPARISONS', [
 "Semanticists find out what a word means by finding contrasts: two sentences that differ in one place, one of which a speaker accepts and the other rejects. “No student has ever been to Paris” is fine; “Some student has ever been to Paris” is not. A theory of “ever” must explain the difference. A language model can be asked the same question without being asked anything: we give it both versions and see which it finds more probable.",
 f"We built {sum(NT.values())} such contrasts in nine tests, each targeting a phenomenon from the literature this article has discussed. In most, the model sees two different contexts and must predict the same continuation, so that the words being scored are identical and only the context differs. We follow Jennifer Hu and Roger Levy's " + a('finding', '2305.13264') + " that probabilities measured directly are a better guide to what a model has learned than its answers when asked, and the method of benchmarks like " + a('BLiMP', '10.1162/tacl_a_00321') + ". An item is passed if the model assigns the licensed version higher probability; chance is 50%.",
 "For three tests a naive comparison would mislead, because a model can pass by word association. If the context mentions rain, “might not be raining” becomes more likely whatever the logic. So for the definite article, epistemic “might” and Moore's paradox we score a difference of differences: how much the critical continuation gains over a neutral one in the licensed context, minus the same gain in the unlicensed context. The association cancels and only the contrast is left."],
 "Script: lm16.py, in the article's source. Models: " + a('Pythia', '2304.01373') + " (EleutherAI), six sizes from 70 million to 2.8 billion parameters, all trained on the same data in the same order. Run locally in November 2026.")
table('Nine tests', ['Test', 'Licensed', 'Unlicensed', 'Source'], [
 ['Negative polarity', '<i>No</i> students have ever been', '<i>Some</i> students have ever been', 'Ladusaw 1979'],
 ['Polarity under “every”', 'Every student <i>who has</i> ever been', 'Some student <i>who has</i> ever been', 'Ladusaw 1979'],
 ['Presupposition: “too”', 'John left early, and Mary left early too', 'John stayed late, and Mary left early too', 'Heim 1990; Kripke 2009'],
 ['Presupposition: “again”', 'The window broke last year, and yesterday it broke again', 'The window was repaired last year, and…', 'Heim 1990'],
 ['Familiarity', 'A man came in. <i>The</i> man…', 'A woman came in. <i>The</i> man…', 'Heim 1982; Kamp 1981'],
 ['Scalar order', 'The soup was warm, if not hot', 'The soup was hot, if not warm', 'Horn 1972'],
 ['Epistemic contradiction', 'Perhaps it is raining, and it might not be', 'It is raining, and it might not be', 'Yalcin 2007'],
 ['Moore’s paradox', 'It is raining, but <i>he</i> doesn’t believe it', 'It is raining, but <i>I</i> don’t believe it', 'Moore 1942'],
 ['Agreement (control)', 'The students in the room are', 'The student in the room are', 'BLiMP']],
 f"Items per test: {', '.join(str(NT[t]) for t in ['ever', 'every', 'too', 'again', 'the', 'scale', 'might', 'moore', 'agree'])}. The familiarity, epistemic and Moore tests are scored as differences of differences against a neutral continuation (“might matter”, “doesn't know why”, “A man”). Agreement is a syntactic control that every model should pass.")
image('Nine tests, six models', 'sizes', 240, 'One row per test (from the top: agreement, negative polarity, polarity under “every”, “too”, “again”, familiarity, scalar order, epistemic contradiction, Moore), one column per Pythia model, from 70M on the left to 2.8B on the right. Square size is accuracy above chance; bright squares are 75% or more, mid-gray 50 to 75%, dim ones below 50%.', 'threshold')
ORD = ['agree', 'ever', 'every', 'too', 'again', 'the', 'scale', 'might', 'moore']
NAMES = {'agree': 'Agreement', 'ever': 'Polarity', 'every': '“every”', 'too': '“too”', 'again': '“again”', 'the': 'Familiarity', 'scale': 'Scales', 'might': '“might”', 'moore': 'Moore'}
table('Results', ['Model'] + [NAMES[t] for t in ORD], [[short(m)] + [pc(acc(m, t)) for t in ORD] for m in PYM],
 'Share of items on which each model prefers the licensed version. Chance is 50%. Below 50% means the model systematically prefers the unlicensed version. With 24 items a score must be above about 70% or below 30% to differ reliably from chance.')
big = PYM[1:]
lo = lambda t, ms=PYM: min(acc(m, t) for m in ms)
hi = lambda t, ms=PYM: max(acc(m, t) for m in ms)
essay('What they learn', 'RESULTS', [
 f"Most of the semantics is learned early. Every model above the smallest passes negative polarity, “every”, “too” and “again” on at least {pc(min(lo(t, big) for t in ['ever', 'every', 'too', 'again']))} of items, and scalar order on at least {pc(lo('scale', big))}. These are phenomena that took formal semanticists decades to describe: that “ever” needs a downward-entailing environment, that “every” creates one in its restrictor, that “too” and “again” presuppose a prior event, that “warm” sits below “hot” on a scale. A model of 160 million parameters, trained only to predict the next word, respects them.",
 f"Familiarity, the contrast at the heart of Heim's and Kamp's dynamic semantics, is mostly learned, between {pc(lo('the', big))} and {pc(hi('the', big))}. Moore's paradox appears with scale: Pythia 160M prefers the wrong version on most items, scoring {pc(acc('EleutherAI/pythia-160m', 'moore'))}, while Pythia 1.4B is at {pc(acc('EleutherAI/pythia-1.4b', 'moore'))} and 2.8B at {pc(acc('EleutherAI/pythia-2.8b', 'moore'))}.",
 f"Epistemic contradiction is the exception. No model we tested passes it: the Pythia models from 160M up all score below chance, between {pc(lo('might', big))} and {pc(hi('might', big))}. “It is raining, and it might not be raining” is, for these models, no worse after a flat assertion than after a hedge, and often better. More parameters, up to 2.8 billion, do not change that."])
essay('What it means', 'IMPLICATIONS', [
 "We should be careful about what this shows. These are small models, the items were written by us, and a test with 24 items has a wide margin of error: a score of 42% is not reliably different from 50%. We also began a run across Pythia's training checkpoints and stopped it before it finished, so we cannot say when in training each contrast is learned. Larger models, and the instruction-tuned assistants that people use, may well pass where these fail.",
 f"Our first version of the epistemic and Moore tests had no neutral continuation. On that version Pythia 160M passed both, at 100%. It had learned not the logic but the words: “perhaps” predicts “might”, and “raining” predicts “raining”. With the control in place its scores fell to {pc(acc('EleutherAI/pythia-160m', 'might'))} and {pc(acc('EleutherAI/pythia-160m', 'moore'))}. A claim that a model understands a contrast is only as good as the control that rules out word association, and several published claims lack one.",
 "With that caution, the pattern is suggestive. The contrasts the models learn early are the ones that a semantics of truth conditions and presupposition handles well. The one they fail is the one that has resisted that semantics for twenty years, the puzzle that drove Yalcin to non-factualism and Holliday and Mandelkern to orthologic. It is a small, local piece of evidence that epistemic “might” is a different kind of thing from the rest of the semantics: not read off the patterns of text, but dependent on a model of what the speaker knows."])
