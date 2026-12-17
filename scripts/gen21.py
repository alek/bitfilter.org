# Article 1.09: an introduction to type theory and category theory, with an eye on research since 2024.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
TD = json.load(open(f'{ROOT}/scripts/tt_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
ANT_FLT = 'https://www.anthropic.com/research/formalizing-fermats-last-theorem'
ANT_FM = 'https://github.com/anthropics/formal-math'
OAI_MATH = 'https://github.com/openai/math'
BUZZ_FLT = 'https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/'
POSTMORTEM = 'https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/'
MATHLIB = 'https://mathlib.org/mathlib_stats.html'
PUTNAM = 'https://trishullab.github.io/PutnamBench/leaderboard.html'
COSMOS = 'https://emilyriehl.github.io/infinity-cosmos/'
NARYA = 'https://narya.readthedocs.io/'

essay('A note before we start', 'A NOTE', [
 "Type theory and category theory began in different places. Type theory came from logic: Bertrand Russell's attempt to block paradoxes, Alonzo Church's typed lambda calculus, Per Martin-Löf's constructive foundations. Category theory came from algebraic topology, as a language for comparing structures. By the 1980s they had turned out to be two descriptions of the same thing, and a third, logic, completed the triangle: propositions are types, types are objects, proofs are programs are arrows.",
 "This article introduces both subjects from the beginning, assuming some programming and some mathematics but no logic or category theory, and then follows them to the research frontier. That frontier moved quickly in 2024–26: univalent type theory acquired a constructive model that means what it should, directed type theory began to do ∞-category theory synthetically, proof assistants built on dependent types became the ground truth for machine-generated mathematics, and in July 2026 a bug in Lean's kernel let a false theorem through.",
 "We go in order: simple types, dependent types, categories, effects, equality and homotopy, cubes, other notions of equality, higher categories, directed type theory, categories in applied work, resources, and machines that check proofs. We also ran two small experiments, on how often a true formula is constructively provable and on how much computing it takes to check a type. The last part lists open problems."],
 "arXiv identifiers were checked against arXiv and DOIs against Crossref; other primary documents were fetched directly. Claims released by AI labs are reported with their formalization status. Figures are current to November 10, 2026.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Three languages for one subject.')
lines('Since 2024', [
 ('Jun 2024', 'A constructive model of homotopy type theory that classically presents ordinary spaces: the equivariant cartesian cubes.'),
 ('Jul 2024', 'Directed univalence is proved in a simplicial type theory, giving the first non-trivial synthetic ∞-categories.'),
 ('Sep 2024', 'Emily Riehl starts a Lean project to formalize ∞-category theory through ∞-cosmoi.'),
 ('Mar 2025', 'Coq is released as Rocq 9.0, completing its rename.'),
 ('Nov 2025', 'AlphaProof, reinforcement learning on Lean proofs, is published in Nature.'),
 ('Feb 2026', 'Sphere packing in dimension 8 is formally verified, its last stages by an AI system.'),
 ('Jul 2026', 'A soundness bug in Lean\'s kernel is found through a bogus AI-assisted proof; fixed within hours.'),
 ('Sep 2026', 'Anthropic releases a 13-million-line Lean proof of Fermat\'s Last Theorem. PutnamBench is saturated.'),
 ('Oct 2026', 'AI labs release research claims whose credibility rests on Lean: OpenAI\'s 721 manuscripts, two ETH refutations.')])
table('Logic, types, categories', ['Logic', 'Type theory', 'Category theory'], [
 ['Proposition', 'Type', 'Object'],
 ['Proof', 'Term (program)', 'Arrow (morphism)'],
 ['A implies B', 'Function type A → B', 'Exponential object Bᴬ'],
 ['A and B', 'Pair type A × B', 'Product'],
 ['A or B', 'Sum type A + B', 'Coproduct'],
 ['For all x, P(x)', 'Dependent function Π', 'Right adjoint to pullback'],
 ['There is x with P(x)', 'Dependent pair Σ', 'Left adjoint to pullback'],
 ['Proof simplification', 'Evaluation (normalization)', 'Equations between arrows'],
 ['Equality of x and y', 'Identity type', 'Path object, ∞-groupoid']],
 'The Curry–Howard–Lambek correspondence. The last row is where homotopy type theory begins (Part 6).')
essay('Three languages', 'CORRESPONDENCE', [
 "The table is the subject of this article in one picture. A proof that A implies B is a function turning evidence for A into evidence for B. A pair of proofs proves a conjunction. Simplifying a proof is running a program. And both proofs and programs compose like arrows in a category: if f goes from A to B and g from B to C, their composite goes from A to C, associatively, with identities.",
 "The correspondence is not a metaphor. William Howard wrote it down for natural deduction in 1969, building on Haskell Curry's observations about combinators; Joachim Lambek proved in the 1970s and 80s that " + a('cartesian closed categories', '10.1007/3-540-17184-3_44') + " are the same as typed lambda calculi; Robert Seely extended it to " + a('dependent types', '10.1017/S0305004100061284') + " in 1984. Each side lends its tools to the others: categories give type theories semantics, type theories give categories an internal language, and logic gives both a notion of truth.",
 "It also explains why the subject matters outside mathematics. Type systems are how programming languages prevent errors, and the most expressive of them, dependent types, can state and check any mathematical theorem. Proof assistants such as Lean, Rocq and Agda are implementations of type theories, and in 2026 they became the means by which machine-generated mathematics is trusted."])
# Part 2
opener(2, 'Simple types', 'SIMPLE|TYPES', 'Terms, types, and the price of termination.')
essay('What a type is', 'CLASSIFIER', [
 "A type classifies values and says what can be done with them: a number can be added to, a function applied, a pair split. Russell introduced types in 1908 to avoid the paradox of the set of all sets that do not contain themselves. Alonzo Church's " + a('simple theory of types', '10.2307/2266170') + " of 1940 brought them to the lambda calculus, the minimal programming language of variables, functions and application, whose untyped form had turned out to be inconsistent as a logic.",
 "In the simply typed lambda calculus every term has a type built from base types by arrows. The function λx. x + 1 has type ℕ → ℕ; a function taking a function, such as λf. f (f 0), has type (ℕ → ℕ) → ℕ. A term applies only to arguments of the right type, and the rules that check this are local and mechanical: a type checker never runs the program.",
 "The type discipline buys a strong guarantee. Every well-typed term of the simply typed lambda calculus has a normal form: evaluation always terminates. William Tait's 1967 " + a('computability method', '10.2307/2271658') + " proves it by defining, for each type, what it means for a term to be well-behaved, and showing every typed term is. That method, now called logical relations, is the ancestor of nearly every normalization proof since, including the synthetic version of Part 8."])
essay('The price', 'EXPRESSIVITY', [
 "Termination has a cost. A language in which every program terminates cannot express every computable function: no type system that guarantees termination can type a universal interpreter for itself. The simply typed lambda calculus cannot even express general recursion, and real programming languages add it back, with the result that a term of type ℕ might loop forever.",
 "For logic, termination is exactly what is wanted. Under Curry–Howard a looping term would be a proof of anything, so a consistent logic needs a terminating calculus. This is why proof assistants based on type theory insist that every recursive definition be shown to terminate, by structural recursion or a well-founded measure, and why programs written in them can be harder to write than in ordinary languages.",
 "Even terminating evaluation can be expensive. Richard Statman showed in 1979 that deciding whether two simply typed terms are equal is " + a('not elementary recursive', '10.1016/0304-3975(79)90007-0') + ": no tower of exponentials of fixed height bounds the time it takes. Tiny terms can have astronomically large normal forms. Part 14 measures this directly."])
essay('Polymorphism', 'POLYMORPHIC', [
 "The identity function λx. x works at every type. System F, discovered by Jean-Yves Girard in 1972 for logic and independently by John Reynolds in " + a('1974', '10.1007/3-540-06859-7_148') + " for programming, makes that explicit: the identity has type ∀α. α → α. Girard proved every System F term terminates, a far harder result, since a polymorphic function can be applied to its own type.",
 "Reynolds then discovered parametricity: a polymorphic function cannot inspect the type it is given, so its behavior is constrained by its type alone. The only total function of type ∀α. α → α is the identity. Philip Wadler later called such consequences “theorems for free”. Parametricity returns at the frontier of the subject, in the internal parametricity behind higher observational type theory (Part 8).",
 "Thierry Coquand and Gérard Huet's " + a('Calculus of Constructions', '10.1016/0890-5401(88)90005-3') + " of 1988 combined polymorphism with dependent types. Extended with inductive types, it became the Calculus of Inductive Constructions, the core of Rocq and, in a variant, of Lean. Most formal mathematics written today is checked in some descendant of it."])

# Part 3
opener(3, 'Dependent types', 'DEPENDENT|TYPES', 'Types that mention values, and two kinds of equality.')
essay('Families of types', 'DEPENDENCY', [
 "In a dependent type theory, types can depend on values. Vec(n) is the type of lists of length exactly n; a function append : Π(m n : ℕ). Vec(m) → Vec(n) → Vec(m + n) states in its type that lengths add. The dependent function type Π(x : A). B(x) generalizes the arrow: the type of the result varies with the argument. The dependent pair Σ(x : A). B(x) generalizes the product.",
 "Per Martin-Löf's " + a('intuitionistic type theory', '10.1016/S0049-237X(08)71945-1') + ", developed from 1971 onward, is the standard system. It has Π and Σ, inductive types such as the natural numbers, a hierarchy of universes (types whose elements are types), and identity types. Under Curry–Howard, Π is “for all” and Σ is “there exists”: a proof that every n has a prime above it is a function taking n to a pair of a number and evidence that it is a prime above n.",
 "Martin-Löf's first version had a type of all types, Type : Type, and Girard showed it was inconsistent, by a type-theoretic version of the Burali-Forti paradox. Universes are stratified for that reason: Type₀ : Type₁ : Type₂ and so on. Managing universe levels is one of the persistent practical nuisances of proof assistants."])
essay('Two equalities', 'EQUALITIES', [
 "Dependent type theory has two kinds of equality. Judgmental, or definitional, equality is what the type checker sees by computing: 2 + 2 and 4 are the same term after evaluation, so a proof about Vec(2 + 2) is a proof about Vec(4) without comment. Propositional equality is a type, Id(a, b), whose elements are proofs that a equals b and which must be constructed like any other proof.",
 "The gap matters. n + 0 and n are judgmentally equal if addition recurses on its second argument, but 0 + n and n are only propositionally equal, by induction. Proof assistant users spend a great deal of effort moving between the two, and much of the design of type theories is about where the line falls.",
 "Martin-Löf's extensional type theory erases the line: any proof of Id(a, b) makes a and b judgmentally equal. That makes many proofs easier and type checking undecidable, because the checker would have to search for equality proofs. The intensional theory keeps checking decidable but loses principles mathematicians expect, such as two functions being equal when they agree on all inputs. Homotopy type theory, cubical type theory and observational type theory are three answers to that tension."])
essay('Deciding equality', 'DECIDABLE', [
 "To check a dependent type, the checker must decide judgmental equality, usually by normalizing both sides and comparing. So normalization is not only a logical nicety: it is what makes type checking an algorithm. Andreas Abel, Joakim Öhman and Andrea Vezzosi proved " + a('decidability of conversion', '10.1145/3158111') + " for Martin-Löf type theory in 2018, mechanized in Agda; Adjedj, Lennon-Bertrand, Maillard, Pédrot and Pujet ported the proof to Coq as " + a('Martin-Löf à la Coq', '2310.06376') + " in 2023, with a certified checker.",
 "It does not always work. Abel and Coquand showed that " + a('normalization fails', '1911.08174') + " in type theory with an impredicative universe of propositions and proof-irrelevant equality, refuting a conjecture of Benjamin Werner. Lean has such features, and Mario Carneiro's analysis of Lean's type theory found its ideal definitional equality undecidable; the kernel implements a decidable approximation that is not transitive.",
 "Lean is nevertheless consistent, and works. The episode shows something characteristic of the field: the systems people use are slightly different from the systems whose properties are proved, and closing that gap is research. Carneiro's " + a('Lean4Lean', '2403.14064') + ", a Lean typechecker written and partly verified in Lean, is one attempt."])
table('Systems in use', ['System', 'Core theory', 'Notes'], [
 ['Lean 4', 'CIC variant, impredicative Prop, quotients', 'Mathlib; most AI theorem proving'],
 ['Rocq (Coq)', 'Calculus of Inductive Constructions', 'Renamed with 9.0, March 2025'],
 ['Agda', 'Martin-Löf type theory', 'Cubical mode; synthetic homotopy theory'],
 ['Idris 2', 'Quantitative type theory', 'Usage-tracked dependent types'],
 ['F*', 'Dependent types, effects, SMT', 'HACL* verified cryptography'],
 ['Isabelle/HOL', 'Higher-order logic, no dependent types', 'seL4; Archive of Formal Proofs'],
 ['Rzk, Narya', 'Simplicial and observational type theories', 'Research prototypes, 2023–26']],
 'Lean, Rocq and Agda store proofs as terms a kernel re-checks; Isabelle follows the LCF style of an abstract type of theorems.')

# Part 4
opener(4, 'Categories', 'CATEGO|RIES', 'Arrows first: functors, Yoneda, adjunctions.')
essay('Arrows first', 'MORPHISMS', [
 "A category is a collection of objects and arrows between them, with an associative composition and an identity arrow on every object. Sets and functions form a category; so do groups and homomorphisms, spaces and continuous maps, types and programs. A functor maps one category to another, preserving composition; a natural transformation maps one functor to another, uniformly in the object.",
 "Samuel Eilenberg and Saunders Mac Lane introduced these notions in " + a('1945', '10.1090/S0002-9947-1945-0013131-6') + " to make precise the idea of a natural isomorphism in algebraic topology. The often-quoted summary is that categories were defined to define functors, and functors to define natural transformations. The point of view is relational: an object is studied through its arrows, not its elements.",
 "That point of view suits computer science. A programming language's types and functions form a category; a type constructor such as List is a functor; a polymorphic function such as reverse : List(α) → List(α) is a natural transformation, and the “theorems for free” of parametricity are naturality equations. Programmers who use map and fold are already using category theory."])
image('A commuting square', 'square', 480, 'Four objects and four arrows: going right then down equals going down then right, and both equal the dashed diagonal composite. Equations between composites, drawn as commuting diagrams, are how category theory states facts.', 'threshold')
essay('Yoneda and adjunctions', 'ADJUNCTION', [
 "The Yoneda lemma says an object is determined by the arrows into it: natural transformations from Hom(−, A) to a functor F correspond exactly to elements of F(A). Consequently, if two objects have naturally isomorphic sets of arrows into them, they are isomorphic. It is the formal version of the relational point of view, and the first theorem of ∞-category theory to be formalized synthetically (Part 10).",
 "Daniel Kan's " + a('adjoint functors', '10.1090/S0002-9947-1958-0131451-0') + " of 1958 are pairs of functors F and G with arrows F(A) → B in bijection with arrows A → G(B). Free and forgetful functors are adjoint; so are pairing with A and functions from A, which is currying. Mac Lane wrote that adjoint functors arise everywhere.",
 "In 1969 F. William Lawvere showed in " + a('Adjointness in foundations', '10.1111/j.1746-8361.1969.tb01194.x') + " that the logical quantifiers are adjoints: ∃ is left adjoint and ∀ right adjoint to substitution. That observation is the bridge from categories to logic. The Π and Σ of dependent type theory are the same adjoints, which is why Seely could interpret Martin-Löf's theory in locally cartesian closed categories."])
essay('Categories as type theories', 'SEMANTICS', [
 "Lawvere's 1963 thesis introduced " + a('functorial semantics', '10.1073/pnas.50.5.869') + ": an algebraic theory is a category with products, and a model is a product-preserving functor into sets. Syntax becomes a category, semantics a functor. Every later categorical semantics of type theory follows that template.",
 "Lambek showed the simply typed lambda calculus corresponds to cartesian closed categories. Seely's 1984 extension to dependent types had a flaw: substitution in syntax is strictly associative, but pullback in a category is defined only up to isomorphism. Martin Hofmann " + a('fixed the interpretation', '10.1007/BFb0022273') + " in 1994, and Pierre Clairambault and Peter Dybjer showed in 2011 that the correct statement is a " + a('biequivalence', '1112.3456') + " of 2-categories, not an equivalence.",
 "That correction is a small instance of the main theme of modern category theory. Strict equalities in syntax correspond to equalities up to coherent isomorphism in semantics, and keeping track of the coherence is the work. In higher category theory, the coherence data is infinite, and type theories that handle it automatically are the subject of Parts 6 to 10."])
essay('Toposes', 'SUBOBJECTS', [
 "A topos is a category that behaves enough like the category of sets to do mathematics in. Grothendieck toposes, categories of sheaves on a site, came from algebraic geometry: they are the generalized spaces of " + a('SGA 4', '10.1007/BFb0081551') + ", built for étale cohomology and the Weil conjectures. Lawvere and Myles Tierney's elementary toposes axiomatize the logical side: finite limits, exponentials and an object of truth values.",
 "The internal logic of a topos is intuitionistic: excluded middle may fail. Tierney recast Paul Cohen's forcing as passing to a " + a('sheaf topos', '10.1007/BFb0073963') + " in which the continuum hypothesis fails. A topos is a universe of sets with its own logic, and a type theory is its internal language.",
 "Both faces lifted to the ∞ setting in Jacob Lurie's " + a('Higher Topos Theory', 'math/0608040') + ". Its ∞-toposes are the models of homotopy type theory, and since 2019 we know that " + a('every ∞-topos', '1904.07004') + " interprets homotopy type theory with univalent universes. Synthetic algebraic geometry and synthetic Stone duality (Part 11) use exactly this: they work inside particular ∞-toposes using type theory as the language."])

# Part 5
opener(5, 'Effects', 'MONADS|AND EFFECTS', 'Monads, handlers, and sixty years to a runtime.')
essay('Monads', 'MONADICITY', [
 "Real programs do more than compute values: they throw exceptions, read state, make choices, wait for input. Eugenio Moggi's " + a('Notions of computation and monads', '10.1016/0890-5401(91)90052-4') + " modeled a program from A to B as an arrow A → T(B), where T is a monad describing the effect. For exceptions T(B) = B + E; for state, T(B) = (B × S)ˢ; for nondeterminism, the set of subsets of B.",
 "Philip Wadler turned Moggi's semantics into a programming technique in " + a('Comprehending monads', '10.1145/91556.91592') + " and " + a('The essence of functional programming', '10.1145/143165.143169') + ". Haskell's IO monad and do-notation followed, and monads became the best-known export of category theory into programming. Their weakness is composition: combining two effects requires a monad transformer, and the order of transformers changes the meaning.",
 "The joke that a monad is just a monoid in the category of endofunctors is accurate. A monad has a unit and a multiplication satisfying associativity and identity laws, exactly as a monoid does, one level up."])
essay('Algebraic effects', 'OPERATIONS', [
 "Gordon Plotkin and John Power proposed in 2003 to present effects by " + a('operations and equations', '10.1023/A:1023064908962') + ", in the style of Lawvere's algebraic theories: state is generated by get and put, nondeterminism by choose. Plotkin and Matija Pretnar added " + a('handlers', '10.1007/978-3-642-00590-9_7') + " in 2009: a handler interprets the operations, and it is a homomorphism out of a free model. Effects compose by combining theories rather than stacking transformers.",
 "The idea reached production. Andrej Bauer and Pretnar's Eff language was a prototype; KC Sivaramakrishnan and colleagues " + a('retrofitted effect handlers onto OCaml', '10.1145/3453483.3454039') + ", and they shipped in OCaml 5 in 2022, where they implement lightweight concurrency. WasmFX, " + a('effect handlers for WebAssembly', '2308.08347') + ", is being standardized as the stack-switching proposal.",
 "From Lawvere's algebraic theories in 1963 to Moggi in 1991, Plotkin and Pretnar in 2009 and OCaml 5 in 2022 is about sixty years. It is a typical path for category theory into practice: an abstract structure, a semantics, a calculus, and finally a feature that most of its users will never connect to its origins."])

# Parts 6-13
exec(open(f'{ROOT}/scripts/gen21b.py').read())
exec(open(f'{ROOT}/scripts/gen21c.py').read())
# Part 14: our test
exec(open(f'{ROOT}/scripts/gen21_test.py').read())

# Part 15
opener(15, 'Open problems', 'OPEN|PROBLEMS', 'Ten questions, a glossary and a reading list.')
lines('Ten open problems', [
 ('1. Semi-simplicial types', 'Can book HoTT define the type of n-truncated semi-simplicial types uniformly in n? Solved in extended theories only.'),
 ('2. Higher observational TT', 'A type theory where equality is computed type by type, univalence holds and computes, and checking is decidable.'),
 ('3. Directed computation', 'A directed univalent type theory for ∞-categories with canonicity and an implementation.'),
 ('4. Homotopy canonicity', 'For book HoTT: is every closed natural number provably equal to a numeral? A constructive proof is a preprint.'),
 ('5. Internal languages', 'Is dependent type theory with Π the internal language of locally cartesian closed ∞-categories?'),
 ('6. Higher inductive types', 'Does every ∞-topos interpret a general schema of higher inductive types with universes?'),
 ('7. Weak n-categories', 'Are the algebraic and Segal-style definitions of weak n-category equivalent for n ≥ 4?'),
 ('8. Cobordism hypothesis', 'A complete, published proof of the classification of fully extended field theories.'),
 ('9. Decidable cores', 'What decidable core for impredicative, proof-irrelevant systems like Lean and Rocq?'),
 ('10. Statement fidelity', 'How to check that a formal statement says what the informal theorem says.')])
essay('The state of the subject', 'ASSESSMENT', [
 "Type theory and category theory in 2026 are one subject with two vocabularies, and the frontier is where they meet. The main foundational questions are about equality: how to make univalence compute, how to extend it to directed structures, how to keep type checking decidable when proofs are irrelevant or types impredicative. The 2024–26 results, the equivariant cubical model, directed univalence and the semantic confirmation in every ∞-topos, are answers to parts of those questions, and each opens further ones.",
 "Higher category theory has gained a second foundation. The analytic approach of Lurie's books, formalized slowly in Lean through ∞-cosmoi, now coexists with a synthetic approach in which ∞-categories are types and their coherences come free. Neither yet covers the material working topologists use, and whether synthetic proofs can be transferred to ordinary mathematics in all cases depends on open semantic problems.",
 "The practical side moved fastest. A type checker became the reward signal for AI theorem provers, benchmarks saturated, and research claims now arrive with proofs too long for any person to read. That shifts the question from whether a proof is correct, which a kernel can check, to whether its statement says what was meant, which no kernel can. The oldest idea in the subject, that a proof is something you can check mechanically, has turned out to be exactly as strong as its definitions."])
shout('Closing', 'TYPES AND|CATEGORIES', loud=True)
lines('Glossary', [
 ('Type', 'A classifier of values; under Curry–Howard, a proposition.'), ('Normal form', 'A term that cannot be evaluated further.'),
 ('Dependent type', 'A type that depends on a value, such as Vec(n).'), ('Judgmental equality', 'Equality the type checker sees by computing.'),
 ('Identity type', 'The type of proofs that two terms are equal; in HoTT, of paths.'), ('Univalence', 'Equivalent types are equal, in a universe.'),
 ('Category', 'Objects and composable arrows with identities.'), ('Functor, adjunction', 'Structure-preserving maps of categories, and their best approximations.'),
 ('Topos', 'A category like sets, with its own internal logic.'), ('∞-category', 'Category with arrows between arrows, all the way up, composing up to coherent homotopy.'),
 ('Kernel', 'The small trusted part of a proof assistant that checks proof terms.'), ('Monad', 'A structure modeling computational effects.')])
lines('Reading list: foundations', [
 ('Books', a('HoTT Book', '1308.0729') + '. ' + a('Introduction to HoTT', '2212.11082') + '. ' + a('Elements of ∞-category theory', '10.1017/9781108936880') + '. ' + a('Polynomial functors', '2312.00990')),
 ('Classics', a('Church 1940', '10.2307/2266170') + '. ' + a('Martin-Löf 1975', '10.1016/S0049-237X(08)71945-1') + '. ' + a('Lawvere 1969', '10.1111/j.1746-8361.1969.tb01194.x') + '. ' + a('Moggi 1991', '10.1016/0890-5401(91)90052-4')),
 ('Cubes', a('CCHM', '1611.02108') + '. ' + a('Normalization', '2101.11479') + '. ' + a('Equivariant model', '2406.18497') + '. ' + a('Homotopy canonicity', '2311.05849'))])
lines('Reading list: frontier', [
 ('Directed', a('Riehl–Shulman', '1705.07442') + '. ' + a('Directed univalence', '2407.09146') + '. ' + a('∞-cosmos semantics', '2607.02420') + '. ' + a('Riehl at ICM', '2510.15795')),
 ('Applied', a('Markov categories', '1908.07021') + '. ' + a('Categorical deep learning', '2402.15332') + '. ' + a('String diagram rewriting', '2012.01847')),
 ('Formal', a('Lean4Lean', '2403.14064') + '. ' + a('Kernel bug postmortem', POSTMORTEM) + '. ' + a('FLT in Lean', ANT_FLT) + '. ' + a('Equational theories', '2512.07087'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 1.09, November 10, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers and primary documents linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref; repositories, blog posts and release notes were fetched directly. Claims not yet reviewed by experts are marked as claims.</dd>
    <dt>Data</dt><dd>Random-formula and normalization experiments run locally in Python (tt21.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('1.09', 'November 10, 2026', 'Type theory and category theory', 'An introduction to type theory and category theory, from simple types and categories to univalence, cubical and directed type theory, higher categories, applied category theory and proof assistants, with research since 2024 and our own experiments',
 'Article 1.09 of bitfilter: an introduction to type theory and category theory with an eye on research since 2024, from Curry–Howard–Lambek to univalence, ∞-categories and machine-checked mathematics.',
 'TYPES AND|CATEGORIES', 'Points joined by arrows into a lattice of commuting squares.', body)
os.makedirs(f'{ROOT}/issues/1/articles/09', exist_ok=True)
open(f'{ROOT}/issues/1/articles/09/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
