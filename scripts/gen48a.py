# Note, part 1 (why specify) and part 2 (TLA+ and its tools) of article 3.12, run from gen48.py via exec().
V = D['variants']; G = D['growth']

essay('A note before we start', 'A NOTE', [
 "In 1993 a microkernel was a research bet with a performance problem. In 2009 one of them, seL4, became the first general-purpose operating-system kernel with a machine-checked proof that its C code implements its specification. The proof took about 200,000 lines of Isabelle and, by its authors' count, about 25 person-years including new tools. Few projects have repeated that effort since. The main reason was cost, not doubt. In 2026 two things are changing that cost. One is new tooling: Rust with Verus, push-button verifiers and proof-oriented languages. The other is language models that write proofs.",
 "This article covers the whole chain. It starts with TLA+, Leslie Lamport's language for specifying concurrent and distributed systems, and its use at Amazon, Microsoft, MongoDB and elsewhere, together with the other tools in the same family (P, Alloy, Ivy, deterministic simulation). It then turns to proof assistants and to the hardest case: verifying operating-system kernels, especially microkernels. It covers seL4, CertiKOS, Hyperkernel and the push-button school, verified hypervisors and file systems, and the new Rust kernels verified with Verus. It asks whether any of this applies to microservices. It ends with the research of 2023–2026 on AI-generated proofs, from benchmarks built on seL4 to a 2026 verification of the xv6 kernel written largely by AI agents, and asks whether kernels that were too expensive to verify can now be built.",
 "Earlier bitfilter articles cover adjacent ground, and this one links to them rather than repeating them: " + a('formal theorem proving in Lean', BF_LEAN) + ", " + a('verification-aware languages, vericoding and vacuous specifications', BF_LANG) + ", " + a('microVMs and isolation', BF_VM) + " and " + a('type theory', BF_TT) + ". A small demonstration runs through parts 8 and 9: a model checker written for this article finds a double-charge bug in a payment service, and a local language model tries to write the property that would catch it. Current to December 15, 2026."])
lines('The field in twelve ideas', [
 ('1. Specify before you build', 'A precise model of a design finds bugs that no test reaches, because tests sample behaviors and a model checker enumerates them.'),
 ('2. TLA+ is math, not code', 'A system is a set of behaviors described by an initial predicate and a next-state relation; properties are formulas about behaviors.'),
 ('3. Model checking is bounded proof', 'TLC and Apalache check every behavior of a small instance; TLAPS proves properties for all instances.'),
 ('4. Industry adopted the cheap end', 'Specs and model checking at design time, then trace validation and testing against the spec; full proofs remain rare.'),
 ('5. Microkernels moved the problem', 'Putting little in the kernel made a complete proof thinkable, once IPC became fast enough to make microkernels practical.'),
 ('6. seL4 proved it is possible', 'Functional correctness down to the binary, plus security proofs, for about 10,000 lines of code.'),
 ('7. Cost decides everything', 'Proof effort grows with the size of the statement and the code; tools, languages and design choices change the constant.'),
 ('8. Push-button needs restraint', 'Designing a kernel so that an SMT solver can verify it automatically trades features for automation.'),
 ('9. Rust changes the ratio', 'Ownership removes much of the reasoning about the heap, and Verus kernels report proof-to-code ratios several times lower than seL4\'s.'),
 ('10. Microservices are distributed systems', 'Their protocols, retries and state machines are what TLA+ and P were built for; their code is usually not worth proving.'),
 ('11. Models now write proofs', 'On seL4 lemmas, Verus system proofs and whole kernels, AI does much of the proof work.'),
 ('12. The specification is the bottleneck', 'A proof shows code meets a spec; nothing machine-checkable shows the spec says what was meant.')])
lines('Milestones', [
 ('1986–1993', 'Mach popularizes the microkernel and its IPC overhead; Chen and Bershad measure the cost; Liedtke\'s L4 cuts IPC time by an order of magnitude.'),
 ('1994–2002', 'Lamport\'s Temporal Logic of Actions (1994), the TLC model checker (1999), Specifying Systems (2002).'),
 ('2009', 'seL4\'s functional-correctness proof; CompCert\'s verified C compiler in Communications of the ACM; PlusCal.'),
 ('2011–2015', 'Amazon engineers use TLA+ on DynamoDB, S3 and other services and publish the experience (2015). IronFleet and Verdi verify distributed systems.'),
 ('2013–2016', 'seL4 binary verification and information-flow proofs; CertiKOS (2015, 2016); Hyperkernel and Komodo (2017); FSCQ and Yggdrasil.'),
 ('2019–2021', 'Apalache; Serval; Perennial; ShardStore at S3; SeKVM; the seL4 Foundation (2020).'),
 ('2023', 'The TLA+ Foundation; Verus (OOPSLA); Baldur shows whole-proof generation by language models.'),
 ('2024', 'Selene and FVEL turn seL4 into a benchmark; Verus at SOSP; VeriSMo; Amazon\'s Rust standard library challenge; trace validation for TLA+.'),
 ('2025', 'Atmosphere: a Verus-verified microkernel; Asterinas; SysMoBench for AI-written TLA+; VeruSAGE-Bench; Systems Correctness Practices at AWS.'),
 ('2026', 'Neuro-symbolic search proves 77.6% of seL4 benchmark theorems (OSDI); KVerus proofs accepted upstream in Asterinas; an agent-assisted proof of xv6 down to RISC-V instructions.')])

# Part 1
opener(1, 'Why specify', 'BLUE|PRINTS', 'Bugs that live in designs, not lines.')
essay('Blueprints', 'BLUEPRINTS', [
 "Leslie Lamport's argument, made in a 2015 essay called " + a('Who Builds a House Without Drawing Blueprints?', BLUEPRINTS) + ", is that programmers should think before they code, and that the clearest way to think is to write a precise description of what a system should do and how it should do it. Code is a poor medium for that thinking, because it fixes many decisions that do not matter to correctness and hides the few that do. A specification can leave out everything except the state the algorithm depends on and the steps that change it.",
 "The bugs that specifications find are design bugs. A distributed protocol that loses an acknowledgment when two nodes fail in a particular order, a cache that serves a stale value after a retry, a lock that is released by the wrong holder after a timeout: none of these is a typo. Each comes from an interleaving that the designer did not imagine. Unit tests rarely cover such interleavings, and integration tests reach them only by luck.",
 "The other benefit is communication. A short formal specification is a contract between the team that designs a protocol and the teams that build on it. The Azure Cosmos DB work in part 3 found that the main value of its specification was to say precisely what users could observe, which even the service's own documentation had stated wrongly."])
essay('What a model checker does', 'CHECK', [
 "A model checker takes a description of a system as a state machine and a property, and explores every reachable state of a finite instance of the system to see whether the property holds. If it fails, the checker returns a counterexample: the shortest sequence of steps from an initial state to a bad one. That trace is often the most useful artifact of the whole exercise, because it tells the designer exactly which interleaving they missed.",
 "The limit is the size of the state space. A system of independent components has a state space that is the product of theirs, so it grows exponentially with the number of components. The demonstration in part 8 shows the effect directly: a payment model with one order has " + f"{G[0]['states']}" + " reachable states, and with four concurrent orders it has " + f"{[g for g in G if g['orders'] == 4 and g['retries'] == 1][0]['states']:,}" + ". Model checkers fight this with symmetry reduction, partial-order reduction and symbolic methods, and practitioners fight it by checking small instances. Most protocol bugs need only two or three nodes and a few messages to show up.",
 "Model checking is therefore a bounded kind of proof: it establishes that a property holds for every behavior of the instances checked, and says nothing about larger ones. Proof assistants remove the bound at the cost of human, and now machine, effort. Industrial practice uses both, and the boundary between them is where much of the research in part 9 sits."])
math('Specifications as formulas', [
 ('A TLA+ specification', r'\mathit{Spec} \;\triangleq\; \mathit{Init} \;\land\; \Box[\mathit{Next}]_{\mathit{vars}} \;\land\; \mathit{Fairness}'),
 ('A safety property (an invariant)', r'\mathit{Spec} \;\Rightarrow\; \Box\,\mathit{Inv}'),
 ('A liveness property', r'\mathit{Spec} \;\Rightarrow\; \Box\,(\mathit{sent} \Rightarrow \Diamond\,\mathit{done})'),
 ('Refinement of a high-level spec', r'\mathit{Impl} \;\Rightarrow\; \exists\, \bar{x} : \mathit{HighSpec}'),
 ('An inductive invariant', r"\mathit{Init} \Rightarrow I \qquad I \land \mathit{Next} \Rightarrow I' \qquad I \Rightarrow \mathit{Inv}")],
 'Init describes the initial states and Next the steps; the box means "always", the diamond "eventually", and [Next]_vars allows steps that leave vars unchanged (stuttering). Refinement with hidden variables x̄ is how TLA+ says that an implementation is a correct version of a more abstract design. The last line is the shape of every safety proof, in TLAPS, Ivy, Dafny or Isabelle.')

# Part 2
opener(2, 'TLA+', 'TLA+', 'Lamport\'s math for systems.')
essay('Behaviors and actions', 'ACTIONS', [
 "In " + a('the Temporal Logic of Actions', TLA94) + " (1994) a system is described by the set of its behaviors, where a behavior is an infinite sequence of states and a state assigns values to variables. An action is a formula relating a state to the next one, with primed variables for the new values: x' = x + 1 is an action that increments x. A specification says which states may start a behavior and which actions may follow one another. TLA+ adds to this the whole of Zermelo–Fraenkel set theory as its data language, so values can be sets, functions, records and sequences without any notion of type.",
 "Two design choices matter in practice. First, specifications are not programs: nothing says how a step happens, only which state changes are allowed. That makes it natural to write nondeterministic specifications, in which a message may be lost or delivered, a node may crash at any moment and a client may retry at any time. Second, specifications allow stuttering steps that change nothing, so that a high-level specification can be refined by a lower-level one that takes many steps where the higher one takes one. Refinement, checked by TLC or proved in TLAPS, is how a design is connected to a more detailed design.",
 "The language is defined in Lamport's book " + a('Specifying Systems', SPECSYS) + " (2002), which is free online, and the " + a('TLA+ home page', TLAHOME) + " collects the video course, the hyperbook and the tools. " + a('Learn TLA+', LEARNTLA) + " by Hillel Wayne is a practical introduction aimed at working programmers, and the community " + a('examples repository', TLAEX) + " collects specifications from Paxos and Raft to cache coherence."])
code('A payment service in TLA+', r"""---------------------------- MODULE Payment ----------------------------
EXTENDS Naturals, Bags
CONSTANTS Orders, MaxRetries
VARIABLES status, retries, charges, seen, net
vars == <<status, retries, charges, seen, net>>

Init == /\ status = [o \in Orders |-> "idle"]
        /\ retries = [o \in Orders |-> MaxRetries]
        /\ charges = [o \in Orders |-> 0]
        /\ seen = {}                       \* request ids the service remembers
        /\ net = EmptyBag                  \* messages in flight

Send(o)  == /\ status[o] = "idle" /\ status' = [status EXCEPT ![o] = "waiting"]
            /\ net' = net (+) SetToBag({<<"req", o>>}) /\ UNCHANGED <<retries, charges, seen>>
Retry(o) == /\ status[o] = "waiting" /\ retries[o] > 0
            /\ retries' = [retries EXCEPT ![o] = @ - 1]
            /\ net' = net (+) SetToBag({<<"req", o>>}) /\ UNCHANGED <<status, charges, seen>>
Serve(o) == /\ BagIn(<<"req", o>>, net)
            /\ charges' = IF o \in seen THEN charges ELSE [charges EXCEPT ![o] = @ + 1]
            /\ seen' = seen \cup {o}                   \* same transaction as the charge
            /\ net' = (net (-) SetToBag({<<"req", o>>})) (+) SetToBag({<<"resp", o>>})
            /\ UNCHANGED <<status, retries>>
Reply(o) == /\ BagIn(<<"resp", o>>, net)
            /\ status' = IF status[o] = "waiting" THEN [status EXCEPT ![o] = "done"] ELSE status
            /\ net' = net (-) SetToBag({<<"resp", o>>}) /\ UNCHANGED <<retries, charges, seen>>
Lose(m)  == /\ BagIn(m, net) /\ net' = net (-) SetToBag({m})
            /\ UNCHANGED <<status, retries, charges, seen>>

Next == \E o \in Orders : Send(o) \/ Retry(o) \/ Serve(o) \/ Reply(o)
        \/ \E m \in BagToSet(net) : Lose(m)
Spec == Init /\ [][Next]_vars

Safe == \A o \in Orders : charges[o] <= 1 /\ (status[o] = "done" => charges[o] = 1)
=========================================================================""",
 'The persisted-deduplication version of the service in part 8, written as TLA+ for illustration. The article\'s checks were run on an equivalent Python model by scripts/demo48.py; this text was not run through TLC, because the machine used for the article has no Java runtime.')
essay('TLC and Apalache', 'TLC', [
 a('TLC', TLC99) + ", written by Yuan Yu with Panagiotis Manolios and Lamport in 1999, is an explicit-state model checker: it enumerates states, stores their fingerprints on disk if needed and checks invariants and temporal properties. It runs in parallel, can be distributed, has a simulation mode that samples long random behaviors, and supports symmetry sets so that interchangeable nodes are not explored separately. It remains the workhorse; the tools are developed in the open in the " + a('tlaplus repository', TLATOOLS) + ".",
 a('Apalache', APALACHE) + " (Konnov, Kukovec and Tran, OOPSLA 2019) is a symbolic model checker. It translates bounded executions of a TLA+ specification into SMT constraints for Z3 and checks them up to a given length, and it can check that an invariant is inductive, which no explicit-state tool can do for unbounded parameters. It needs type annotations, which it infers or checks with its own type system. " + a('The project', APALACHE_WEB) + " was developed largely at Informal Systems, where it was used on blockchain protocols.",
 "The two are complementary. TLC is faster on small finite instances with rich data and is the default. Apalache handles large or unbounded integer domains and inductive-invariant checks, which makes it a stepping stone toward proof."])
essay('TLAPS and refinement', 'TLAPS', [
 "The " + a('TLA+ Proof System', TLAPS) + " checks hierarchical, human-written proofs of TLA+ theorems. A proof is a tree of claims, each discharged by a backend: SMT solvers, the Zenon tableau prover or Isabelle/TLA+. Proofs of safety follow the pattern on the formula page: find an inductive invariant, prove that the initial states satisfy it, that every step preserves it, and that it implies the property. Liveness proofs are much harder and much rarer.",
 "Proof remains the expensive end of TLA+ practice. Industrial users mostly model-check, and the proofs that exist tend to cover published algorithms (Paxos variants, Byzantine consensus, Raft reconfiguration) rather than whole systems. The hard part is the inductive invariant, which for real protocols can have dozens of conjuncts. That is exactly the step that the LLM-assisted invariant synthesis of part 9 targets.",
 "Refinement deserves a separate mention, because it is how TLA+ connects levels. One proves or checks that a detailed specification, with message queues and timeouts, implements an abstract one, in which an operation simply happens atomically. The same idea is the backbone of seL4's proof in part 6, where it connects an abstract specification to C code and C code to the binary."])
table('The TLA+ toolbox', ['Tool', 'What it does', 'When to use it'], [
 [a('TLC', TLATOOLS), 'Explicit-state model checking and simulation', 'Default: small instances, rich data'],
 [a('Apalache', APALACHE_WEB), 'Symbolic bounded model checking with SMT', 'Large integer domains, inductive invariants'],
 [a('TLAPS', TLAPS), 'Checked hierarchical proofs', 'Unbounded correctness of a core algorithm'],
 [a('PlusCal', PLUSCAL), 'Pseudocode-like language translated to TLA+', 'Algorithms with processes and labels'],
 ['VS Code extension', 'Editing, checking, debugging of TLC traces', 'Everyday work'],
 [a('Trace validation', TRACEVAL), 'Checks recorded executions of a program against the spec', 'Keeping code and spec in sync']],
 'All are open source. Since April 2023 the ' + a('TLA+ Foundation', TLAF) + ', ' + a('launched by the Linux Foundation', TLAF_PR) + ' with Amazon Web Services, Microsoft and Oracle as founding members, has stewarded the language and funded the tools, which had depended on Microsoft Research and a few volunteers. PlusCal is the entry point for many engineers, because it reads like the pseudocode in a design document.')
