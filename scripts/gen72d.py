# Parts 6 (harmonic analysis and operators) and 7 (algebra and groups) of article 5.12.

opener(6, 'Harmonic analysis and operators', 'NEEDLES|AND WAVES', 'Kakeya, restriction, Falconer, invariant subspaces and Baum–Connes.')

essay('The Kakeya conjecture', 'KAKEYA', [
 "How small can a set be that contains a unit-length needle pointing in every direction? In the plane, Besicovitch showed in 1919 that such a set can have zero area, which is startling. The Kakeya conjecture says it cannot be small in the sense of dimension: in n-dimensional space, such a set must have full dimension n. It was proved in the plane by Roy Davies in 1971, and in three dimensions only in February 2025 by Hong Wang and Joshua Zahl (" + a('arXiv', WANG_ZAHL) + "), a result celebrated as one of the major theorems of the decade.",
 "OpenAI's October 25 manuscript on local smoothing for the wave equation claims the conjecture in every dimension, both the Kakeya maximal and dimension conjectures, as a consequence of a sharp local smoothing estimate for waves, a conjecture of Christopher Sogge (" + a('manuscript', SMOOTH_OAI) + "), with a Lean formalization of the Kakeya statement.",
 "The Kakeya problem is the simplest of a hierarchy of conjectures in harmonic analysis, about how waves concentrate, and it was seen as a gateway to the others. If the all-dimensions claim holds, the route through local smoothing, from the top of the hierarchy down, inverts the usual strategy, which worked up from Kakeya."],
 status('Proved (tracker), October 26, all dimensions.', 'Lean (Kakeya statement) and written.', a('Wikipedia', WP('kakeya-conjecture')) + '; ' + a('Wang and Zahl', WANG_ZAHL) + '; ' + a('manuscript', SMOOTH_OAI) + '.'))

essay('The restriction conjecture', 'RESTRICTION', [
 "A function on a curved surface, like a sphere, can be extended to all of space as a sum of waves whose frequencies lie on that surface. Elias Stein conjectured around 1967 that the curvature forces these waves to spread out, so that their sum is small in an average sense, measured by L<sup>p</sup> norms, for every p beyond a critical value. The conjecture underlies estimates for the wave and Schrödinger equations and is stronger than Kakeya.",
 "The same local smoothing manuscript claims Stein's spherical restriction estimates throughout the interior of the conjectured range, with Lean; the tracker notes that the endpoint on the scaling line is not claimed.",
 "Restriction estimates are the bridge between the geometry of curved surfaces and the behavior of dispersive equations; proving them in the full open range would make a large body of conditional estimates unconditional. The missing endpoint is the kind of technical remainder that often takes its own paper."],
 status('Proved (tracker), October 26, interior of the range.', 'Lean and written; endpoints not claimed.', a('Wikipedia', WP('restriction-conjecture')) + '; ' + a('manuscript', SMOOTH_OAI) + '.'))

essay('Falconer\'s distance problem', 'DISTANCES', [
 "Take a set of points in the plane and record all the distances between pairs of them. Kenneth Falconer asked in 1985 how large a set must be, measured by fractal (Hausdorff) dimension, before its set of distances has positive length. He conjectured that dimension greater than half the ambient dimension suffices. The best result in the plane before 2026 was dimension 5/4 (Guth, Iosevich, Ou and Wang, 2020), against the conjectured 1.",
 "OpenAI's September 23 manuscript claims the conjecture in all dimensions (" + a('manuscript', FALCONER_OAI) + "), with a Lean challenge; the tracker records it as 'proof claimed' despite the formal link, reflecting the status recorded at the time.",
 "Falconer's problem is a continuous cousin of the Erdős distinct distances problem, solved by Guth and Katz in 2010. Its techniques, decoupling and incidence geometry, are shared with Kakeya and restriction, and the three claims arrived from the same source within a month."],
 status('Proof claimed (tracker), October 6.', 'Written; Lean challenge posted.', a('Wikipedia', WP('falconer-distance-conjecture')) + '; ' + a('manuscript', FALCONER_OAI) + '.'))

essay('The invariant subspace problem', 'INVARIANT', [
 "A matrix acting on a finite-dimensional space always has an eigenvector, a direction it maps to itself, so it always has a nontrivial invariant subspace. Does every bounded operator on an infinite-dimensional Hilbert space, the setting of quantum mechanics, also have a closed invariant subspace other than zero and the whole space? Per Enflo and Charles Read found operators without one on other Banach spaces in the 1970s and 1980s, but Hilbert space, the most important case, stayed open. In 2023 Enflo posted a claimed positive answer, which has not been accepted.",
 "On December 2 Anthropic released a negative answer credited to an internal Claude model: a bounded operator on ℓ² with no nontrivial closed invariant subspace, built as a limit of nilpotent operators, with a Lean proof (" + a('paper', ANT_ISP_PAPER) + "; " + a('Lean', ANT_ISP) + "). Within a week Catalin " + a('Badea', BADEA) + " showed such operators are abundant and refuted a related conjecture about real Banach spaces, and other authors extended the construction to reflexive L<sup>p</sup> spaces (" + a('Mathur and Gupta', MATHUR_GUPTA) + ").",
 "A counterexample means there is no general structure theory of operators on Hilbert space built on invariant subspaces; spectral theory must make do with weaker tools. The fast, independent follow-up work by operator theorists is the best evidence so far that the construction is right."],
 status('Disproved (tracker), December 2.', 'Lean; independent follow-up papers within a week.', a('Wikipedia', WP('invariant-subspace-problem')) + '; ' + a('Badea', BADEA) + '.'))

essay('Baum–Connes', 'BAUM-CONNES', [
 "The Baum–Connes conjecture (1982) predicts that two ways of computing a topological invariant, K-theory, of a group agree: one from the geometry of the group's actions, the other from an algebra of operators built from the group. It implies the Novikov conjecture on the topology of manifolds and the Kadison–Kaplansky conjecture on idempotents. A version 'with coefficients' was shown false by Higson, Lafforgue and Skandalis in 2002, but the original was open.",
 "OpenAI's September 23 manuscript claims a torsion-free group for which the assembly map of the reduced conjecture fails to be injective (" + a('manuscript', BC_OAI) + "). There is no formal proof; the tracker lists 'disproof claimed'.",
 "Injectivity is the half of Baum–Connes that implies the Novikov conjecture, so a failure of injectivity removes that route to Novikov for the group in question, though it does not disprove Novikov itself. Specialists will want to see the group explicitly and check the construction; until a written account by operator algebraists appears, this is among the less settled entries."],
 status('Disproof claimed (tracker), October 6.', 'Written only.', a('Wikipedia', WP('baum-connes-conjecture')) + '; ' + a('manuscript', BC_OAI) + '.'))

opener(7, 'Algebra and groups', 'RINGS AND|GROUPS', 'Five problems in algebra, four of them settled by counterexamples.')

essay('Köthe\'s conjecture', 'KÖTHE', [
 "In a ring, an element is nilpotent if some power of it is zero, and an ideal is nil if all its elements are. Gottfried Köthe conjectured in 1930 that if a ring has no nonzero two-sided nil ideals, it has no nonzero one-sided nil ideals either. It was called the oldest open problem in ring theory, with dozens of equivalent forms; one is Krempa's matrix form, about 2 × 2 matrices over nil rings.",
 "On September 3 Tom Adamczewski of Epoch AI posted a counterexample found by a pre-release OpenAI model, GPT-6 Astra, running in Epoch's harness for Lean open problems; the model also wrote the Lean proof (" + a('repository', KOTHE_LEAN) + "). A human account with Bernhard Böhmler and Rene Marczinzik followed (" + a('arXiv', ADAM_KOTHE) + "), then a short construction by Be'eri Greenfeld, B. King and Leandro Vendramin (" + a('arXiv', GKV_KOTHE) + ") and an exposition for ring theorists by Pace Nielsen and Manuel Reyes (" + a('arXiv', NIELSEN_REYES) + ").",
 "This is the clearest case on the list of a result absorbed by the community: formal proof, several human proofs, a simplification and an exposition within three months. For ring theory it ends a ninety-six-year search and closes, by the same token, the many equivalent problems."],
 status('Disproved (tracker), September 3.', 'Lean (written by the model); three human expositions.', a('Wikipedia', W_KOTHE) + '; ' + a('Nielsen and Reyes', NIELSEN_REYES) + '.'))

essay('The finitistic dimension conjecture', 'FINITISTIC', [
 "In the representation theory of finite-dimensional algebras, each module has a projective dimension, roughly the length of the shortest way to build it from the simplest modules. Hyman Bass asked in 1960 whether, for a given algebra, the finite projective dimensions are bounded; the conjecture that they are became one of the central 'homological conjectures'. A 'big' variant allowing infinitely generated modules had long been known to behave differently; the 'little' version, about finitely generated modules, was open.",
 "OpenAI's September 23 manuscript constructs an algebra of infinite little finitistic dimension (" + a('manuscript', FIND_OAI) + "), with Lean.",
 "The finitistic dimension conjecture implied several others in the same family, so its failure reopens how they relate; the hierarchy of homological conjectures has to be redrawn around an explicit algebra."],
 status('Disproved (tracker), October 6.', 'Lean and written.', a('Global dimension', W_GLOBDIM) + '; ' + a('manuscript', FIND_OAI) + '.'))

essay('The Auslander–Reiten conjecture', 'AUSLANDER', [
 "Another of the homological conjectures, from Maurice Auslander and Idun Reiten in 1975: if a module M over an Artin algebra has no higher extensions with itself or the algebra, then M is projective. It is related to the Nakayama conjecture and the generalized Nakayama conjecture, and was known in many special classes of algebras.",
 "OpenAI's September 23 release claims an explicit counterexample (" + a('manuscript', AR_OAI) + "), with Lean.",
 "With finitistic dimension and Auslander–Reiten both failing in the same release, the representation theory of algebras lost two organizing conjectures at once. Specialists are now asking which of the remaining homological conjectures, such as Nakayama's, survive."],
 status('Disproved (tracker), October 6.', 'Lean and written.', a('Auslander–Reiten theory', W_ART) + '; ' + a('manuscript', AR_OAI) + '.'))

essay('The Alperin weight conjecture', 'ALPERIN', [
 "For a finite group and a prime p, Jonathan Alperin conjectured in 1986 that the number of irreducible modular representations, those over a field of characteristic p, equals a number computed from the group's p-subgroups, its 'weights'. It is one of several 'local-global' conjectures in the representation theory of finite groups, predicting global invariants from local data, and it was reduced in the 2010s to checking finite simple groups.",
 "OpenAI's September 23 manuscript claims the blockwise version for all finite groups (" + a('manuscript', ALPERIN_OAI) + "). There is no formal proof.",
 "Local-global conjectures are the central program of finite group representation theory, and the classification of finite simple groups makes such reductions possible but long. A proof would probably be checked case by case against the classification by the specialists who carried out the reductions."],
 status('Proof claimed (tracker), October 6.', 'Written only.', a('Modular representation theory', W_MODREP) + '; ' + a('manuscript', ALPERIN_OAI) + '.'))

essay('Thompson\'s group F', 'THOMPSON', [
 "Thompson's group F consists of piecewise-linear maps of the interval [0, 1] to itself with breakpoints at dyadic fractions and slopes that are powers of two. Whether it is amenable, roughly whether it admits a finitely additive invariant notion of average, was asked by Ross Geoghegan in 1979 and is famous for its history of announced proofs, in both directions, that were later withdrawn.",
 "OpenAI's September 23 manuscript claims that F is not amenable (" + a('manuscript', THOMPSON_OAI) + "), with Lean; the tracker records an exposition by Sang-hyun Kim and Yash Lodha.",
 "A non-amenable F would be a natural finitely presented example of a non-amenable group with no free subgroups, a phenomenon that earlier required elaborate constructions. Given the problem's history, the Lean proof matters more here than usual."],
 status('Resolved (tracker), October 6: F is not amenable.', 'Lean; human exposition reported.', a('Thompson groups', W_THOMPSON) + '; ' + a('Amenable groups', W_AMEN) + '.'))
