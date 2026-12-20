# The Zen of Computation

*The Art of Thinking Computationally*

## Working Curriculum

This is a provisional 108-lesson plan. Draft links open canonical manuscript sources; planned lessons have not yet been written. Lesson numbers describe book order, not publication dates.

## Part 1 · The Way of the Question

Turn an informal request into a computational question whose answer can be checked.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| [001. The Unfinished Question](manuscript/lessons/001-the-unfinished-question.md) | specification, constraints, tie-breaking | Turn an ambiguous request into explicit inputs, constraints, outputs, and a rule for ties. | None | Draft |
| 002. The Question and the Occasion | problems, instances, generalization | Distinguish a general computational problem from one instance of that problem. | 001 | Planned |
| 003. The Empty Basket | sets, membership, empty inputs | Specify membership and handle an empty collection without inventing an answer. | 001 | Planned |
| 004. The Two Promises | logic, implication, quantifiers | Distinguish necessary and sufficient conditions and interpret a quantified requirement. | 002, 003 | Planned |
| 005. The One Contrary Stone | counterexamples, proof, testing | Use a counterexample to refute a general claim and explain what successful tests establish. | 004 | Planned |
| 006. The Map of the Garden | abstraction, models, assumptions | State what a model includes, what it omits, and which conclusions depend on that choice. | 001, 002 | Planned |
| 007. The Same Offering | functions, inputs, outputs | Describe a function through its domain, output, and behavior on the same input. | 003, 006 | Planned |
| 008. The Changed Bowl | state, assignment, transitions | Trace how a sequence of operations changes a small system's state. | 007 | Planned |
| 009. The Instructions That Obeyed | syntax, semantics, execution | Distinguish well-formed instructions from instructions that implement the intended task. | 001, 008 | Planned |

## Part 2 · The Nature of Emptiness

Understand how a finite machine represents information and what a representation can preserve.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 010. The Two Marks | binary, positional notation, bits | Encode and decode small integers and account for the available bit patterns. | 003 | Planned |
| 011. The Unwritten Character | text encoding, Unicode, representation | Explain why a character, its code point, and its encoded bytes are different objects. | 010 | Planned |
| 012. The Two Measures | types, units, valid operations | Detect an operation that mixes incompatible meanings despite compatible numeric representations. | 007, 010 | Planned |
| 013. The Names on the Bowl | identity, references, aliasing | Trace a change when two names refer to the same mutable object. | 008, 012 | Planned |
| 014. The Rooms of Memory | memory, instructions, storage | Follow a small instruction-and-data model and distinguish memory from persistent storage. | 008, 010 | Planned |
| 015. The Scribe and the Interpreter | languages, compilation, interpretation | Explain how a written program acquires executable meaning through an implementation. | 009, 014 | Planned |
| 016. The Repeated Message | compression, lossless encoding, lossy encoding | Distinguish exact reconstruction from a representation that deliberately discards information. | 010, 011 | Planned |
| 017. The Missing Mark | redundancy, error detection, communication | Show how a simple redundant representation detects some transmission errors and misses others. | 010, 016 | Planned |
| 018. The Unexpected Message | counting, probability, information | Relate a finite collection of possible messages to the bits needed to distinguish them. | 003, 010, 016 | Planned |

## Part 3 · The Vessels of Knowledge

Choose structures by their operations, relationships, and promises about stored data.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 019. The Ordered Drawers | arrays, linked structures, access patterns | Compare direct access with traversal and identify the operation each representation favors. | 013, 014 | Planned |
| 020. The Waiting Novices | stacks, queues, ordering | Trace stack and queue operations and choose an order appropriate to a stated task. | 008, 019 | Planned |
| 021. The Name at the Gate | maps, hash tables, collisions | Explain key lookup, equality, and collision handling without confusing a key with its location. | 011, 012, 019 | Planned |
| 022. The Rooms Within Rooms | trees, hierarchy, traversal | Represent a hierarchy and trace a tree traversal. | 019, 020 | Planned |
| 023. The Paths Between Gardens | graphs, vertices, edges | Model connections as a graph and distinguish connectivity from physical distance. | 006, 022 | Planned |
| 024. The Vessel and Its Promise | abstract data types, invariants, interfaces | Separate an operation's contract from the representation that implements it. | 007, 019, 020 | Planned |
| 025. The Register After Nightfall | persistence, data lifecycle, durability | Identify what must survive a program's termination and how that changes the data model. | 014, 024 | Planned |
| 026. The Question That Moved the Index | queries, indexes, data organization | Explain why an index speeds some queries while adding storage and maintenance costs. | 019, 021, 025 | Planned |
| 027. One Name in Two Registers | keys, relationships, schemas, provenance | Model identity and relationships and trace the origin of a stored value. | 012, 025, 026 | Planned |

## Part 4 · The Path of Action

Construct procedures and establish why their steps produce the promised result.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 028. The Repeated Step | iteration, loop state, tracing | Trace an iterative procedure and identify the state that changes on each repetition. | 008, 009, 020 | Planned |
| 029. The Returning Path | recursion, base cases, call structure | Trace a recursive procedure and identify its base case and decreasing subproblem. | 007, 022, 028 | Planned |
| 030. The Bowl That Kept Its Shape | loop invariants, correctness, postconditions | Use an invariant to connect initialization, repeated steps, and the final result. | 004, 005, 028 | Planned |
| 031. The Divided Task | divide and conquer, composition, subproblems | Break a task into smaller instances and explain how their answers combine. | 023, 029, 030 | Planned |
| 032. The Nearest Gift | greedy strategies, counterexamples, local choice | Find a counterexample to an attractive local-choice rule and state when it is justified. | 005, 023, 031 | Planned |
| 033. The Remembered Path | memoization, dynamic programming, overlapping subproblems | Identify repeated subproblems and reuse their results under a stated recurrence. | 021, 029, 031 | Planned |
| 034. The Books in Order | sorting, searching, preconditions | Explain how ordering supports search and verify the assumptions a search procedure needs. | 019, 028, 030 | Planned |
| 035. The Promise Between Scribes | interfaces, decomposition, side effects | Compose procedures using explicit contracts and track side effects that cross the boundary. | 007, 013, 024, 030 | Planned |
| 036. The Last Step | termination, progress measures, correctness | Give a progress argument for termination and distinguish it from partial correctness. | 029, 030, 035 | Planned |

## Part 5 · The Measure of Effort

Analyze computational work and connect the analysis to finite workloads and measurements.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 037. The Counting of Footsteps | cost models, input size, primitive operations | Choose an input-size measure and a cost model before counting a procedure's work. | 028, 034 | Planned |
| 038. The Mountain and the Pebble | asymptotic notation, bounds, growth | Interpret asymptotic bounds while identifying what information the notation omits. | 004, 037 | Planned |
| [039. The Gift of a Faster Machine](manuscript/lessons/039-the-gift-of-a-faster-machine.md) | growth rates, hardware speedup, capacity | Calculate how a fixed-factor speedup changes the feasible input size under stated cost models. | 037, 038 | Draft |
| [040. The Hidden Loop](manuscript/lessons/040-the-hidden-loop.md) | composition of costs, membership, nested work | Expose repeated work inside a helper operation and derive its total cost. | 021, 028, 037, 038 | Draft |
| 041. The Unfortunate Pilgrim | worst case, average case, input distributions | Distinguish worst-case guarantees from averages that depend on a stated input distribution. | 018, 034, 037, 038 | Planned |
| 042. The Patient Collector | amortized analysis, sequences, resizing | Bound the total cost of a sequence that contains occasional expensive operations. | 019, 037, 040 | Planned |
| 043. The Infinite Library | time-space tradeoffs, caching, recomputation | Compare storing an intermediate result with recomputing it under resource constraints. | 021, 033, 037 | Planned |
| [044. The Dogmatic Novice](manuscript/lessons/044-the-dogmatic-novice.md) | constants, crossover points, finite workloads | Find the crossover of two modeled costs and explain why asymptotic order alone cannot choose a finite implementation. | 037, 038, 039 | Draft |
| 045. The Unmeasured Improvement | benchmarking, workloads, reproducibility | Design a repeatable performance comparison and keep measured time separate from operation counts. | 037, 040, 044 | Planned |

## Part 6 · The Limits of Attainment

Recognize different limits on computation and make explicit changes to a problem or its guarantees.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 046. The Machine of Rules | finite automata, states, recognition | Trace a finite-state recognizer and identify the memory its model permits. | 008, 009, 028 | Planned |
| 047. The Interpreter Within | models of computation, universality, simulation | Explain the idea of a machine interpreting a description of another computation. | 015, 029, 046 | Planned |
| 048. The Novice Who Waited | computability, halting, decidability | Explain the distinction between an unfinished computation and a general undecidability result. | 036, 047 | Planned |
| 049. The Old Problem in New Robes | reductions, problem recognition, equivalence | Recognize a familiar computational problem inside a new specification and explain the direction of a reduction. | 002, 006, 023, 038 | Planned |
| 050. The Certificate at the Gate | verification, certificates, search | Distinguish finding a proposed answer from checking a supplied certificate. | 004, 030, 037, 049 | Planned |
| 051. The Roads of Two Kingdoms | complexity classes, P and NP, open questions | State the roles of efficient solution and efficient verification without assuming that P equals or differs from NP. | 038, 049, 050 | Planned |
| 052. The Journey Through Every Garden | combinatorial growth, exact solutions, problem structure | Identify why a natural exhaustive formulation grows rapidly without treating that formulation as a proof of a lower bound. | 023, 039, 049, 051 | Planned |
| 053. The Narrow Gate | restricted instances, structural assumptions, tractability | Explain how a restriction can change a problem and why a result for restricted instances needs that qualification. | 006, 049, 052 | Planned |
| 054. The Price of a Promise | approximation, heuristics, guarantees | Distinguish an exact answer, a guaranteed approximation, and a heuristic result under explicit assumptions. | 001, 032, 051, 053 | Planned |

## Part 7 · The Imperfect Number

Understand finite numerical representations and judge the accuracy of a computed answer.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| [055. The Bowl That Would Not Fill](manuscript/lessons/055-the-bowl-that-would-not-fill.md) | floating point, binary fractions, equality | Explain why finite binary representations affect decimal arithmetic and choose an appropriate comparison policy. | 010, 012, 018 | Draft |
| 056. The Last Grain | rounding, significant figures, range | Account for rounding and representable range without confusing precision with accuracy. | 012, 055 | Planned |
| 057. The Vanishing Difference | cancellation, error accumulation, summation | Trace how subtraction and repeated operations can amplify or expose numerical error. | 028, 055, 056 | Planned |
| 058. The Shaking Ruler | conditioning, sensitivity, input error | Distinguish a sensitive problem from an inaccurate implementation of a well-conditioned one. | 006, 055, 057 | Planned |
| 059. The Safer Path | numerical stability, equivalent formulas, algorithm choice | Compare algebraically equivalent computations that behave differently in finite arithmetic. | 035, 055, 057, 058 | Planned |
| 060. The Grid Across the River | discretization, step size, approximation | State what a discrete approximation replaces and identify its sources of error. | 006, 028, 055, 058 | Planned |
| 061. The Repeated Approximation | iteration, convergence, fixed points | Trace an iterative numerical method and separate apparent progress from a convergence guarantee. | 028, 036, 059, 060 | Planned |
| 062. The Time to Stop | stopping criteria, tolerances, scale | Choose a stopping rule with explicit absolute and relative scales and a finite resource limit. | 012, 056, 058, 061 | Planned |
| 063. The Answer Examined Again | residuals, independent checks, validation | Check a numerical result independently and explain why a small residual may not imply a small solution error. | 030, 058, 059, 062 | Planned |

## Part 8 · The Many and the One

Follow programs into operating systems, shared resources, networks, and partial failure.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 064. The Monastery Running IRIX | portability, interfaces, dependencies | Identify the environmental assumptions on which a program's portability depends. | 014, 015, 035 | Planned |
| 065. The Work Behind the Gate | operating systems, processes, resource management | Explain how an operating system mediates program execution, isolation, and shared resources. | 014, 024, 035, 064 | Planned |
| 066. The Portable Monastery | containers, packaging, isolation | Distinguish packaging dependencies from removing every assumption about the host environment. | 035, 064, 065 | Planned |
| 067. Two Monks and One Bowl | concurrency, shared state, atomicity | Trace an interleaving that violates a shared-state invariant. | 008, 013, 030, 065 | Planned |
| 068. The Locked Courtyard | synchronization, deadlock, resource ordering | Explain a deadlock and evaluate a simple ordering discipline under stated assumptions. | 020, 036, 065, 067 | Planned |
| 069. The Thousand Idle Monks | parallelism, serial fractions, Amdahl's law | Calculate the limit imposed by a serial fraction under an explicit parallel speedup model. | 037, 039, 044, 067 | Planned |
| 070. The Messenger on the Road | networks, latency, retries, idempotence | Distinguish delay from failure and explain why retrying an operation may change its effect. | 017, 035, 065, 067 | Planned |
| 071. The Ledger Written Twice | transactions, isolation, durability | Specify a multi-step update that must preserve an invariant despite concurrent work or failure. | 025, 027, 030, 067, 070 | Planned |
| 072. The General at the Gate | distributed coordination, fault models, conflicting observations | Explain why agreement depends on communication and fault assumptions, including arbitrary participant behavior. | 004, 050, 067, 070, 071 | Planned |

## Part 9 · The Uncertain World

Reason about sampling, randomness, inference, and the limits of what observations establish.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 073. The Borrowed Chance | conditional probability, base rates, Bayesian reasoning | Update a probability using explicit conditioning events and the relevant base rate. | 003, 004, 018 | Planned |
| 074. The Noisy Bell | sampling, selection bias, measurement | Identify how an observation process changes the population a sample can represent. | 006, 018, 073 | Planned |
| 075. The Average Pilgrim | expectation, variance, distributions | Compute a simple expectation and show what the mean conceals about variation. | 018, 041, 073 | Planned |
| 076. The Moving Estimate | estimation, uncertainty intervals, repeated sampling | Interpret an estimate and its uncertainty under a clearly stated sampling model. | 074, 075 | Planned |
| 077. The Shuffled Path | randomized algorithms, random seeds, reproducibility | Separate an algorithm's random choices from uncertainty in its inputs and reproduce a simulation run. | 028, 041, 045, 075 | Planned |
| 078. The Paper World | Monte Carlo, simulation, model validation | Use simulation to investigate a defined model and identify which real-world claims the model does not establish. | 006, 060, 075, 077 | Planned |
| 079. The Tide and the Bell | association, causation, confounding | Construct an alternative explanation for an association and state what extra evidence a causal claim requires. | 004, 006, 073, 074 | Planned |
| 080. The Convenient Measure | metrics, aggregation, uncertainty reporting | Examine how an aggregate measure changes the question and may hide important variation. | 001, 012, 074, 075, 076 | Planned |
| 081. The Surprise in the Message | entropy, information, coding | Interpret information content and entropy for a simple discrete distribution. | 016, 018, 073, 075 | Planned |

## Part 10 · The Seeking Mind

Formulate objectives and constraints, then choose methods and guarantees suited to the task.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 082. The Garden of Possibilities | optimization, objectives, decision variables | Write a small optimization model with explicit choices, objective, and constraints. | 001, 006, 023, 054 | Planned |
| 083. The Forbidden Path | feasibility, constraints, inconsistent requirements | Identify an infeasible set of requirements before searching for a best solution. | 004, 030, 082 | Planned |
| 084. The Nearby Hill | local and global optima, gradients, landscapes | Explain why local improvement need not produce a global optimum. | 032, 058, 061, 082 | Planned |
| 085. The Flat Garden | linear programming, convexity, geometry | Interpret a small linear optimization problem geometrically and state the assumptions supporting a global conclusion. | 006, 012, 082, 083, 084 | Planned |
| 086. The Loosened Rope | relaxation, bounds, comparison | Explain how relaxing a constraint can yield a bound rather than a feasible answer to the original problem. | 049, 054, 082, 083 | Planned |
| 087. The Competing Gifts | multiple objectives, Pareto comparisons, tradeoffs | Identify dominated choices and make the remaining value tradeoffs explicit. | 004, 006, 080, 082 | Planned |
| 088. The Patient Search | search strategies, heuristics, resource limits | Compare search strategies using their information, resource budget, and stopping conditions. | 023, 031, 032, 033, 054, 082 | Planned |
| 089. The Changed Price | sensitivity, robustness, assumptions | Test how an optimized choice changes when costs or constraints change. | 058, 076, 082, 085, 087 | Planned |
| 090. The Perfect Measure | proxy objectives, incentives, unintended outcomes | Construct an example where improving a chosen metric makes the intended situation worse. | 001, 006, 079, 080, 082, 087 | Planned |

## Part 11 · The Learning Machine

Connect learning from examples with representation, optimization, and evidence about new cases.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 091. The Rule Among Examples | training, inference, loss functions | Distinguish fitting a rule to examples from applying the fitted rule to a new input. | 007, 074, 076, 082 | Planned |
| 092. The Painted Boundary | features, classification, regression | Relate a representation and prediction target to a simple learned decision rule. | 012, 023, 073, 091 | Planned |
| 093. The Simple Apprentice | baselines, parsimony, regularization | Compare a learned model with a transparent baseline using a stated evaluation objective. | 044, 080, 084, 091, 092 | Planned |
| 094. The Unseen Forest | generalization, overfitting, validation | Separate fitting performance from evidence about new cases and assign distinct roles to training, validation, and test data. | 074, 076, 091, 092, 093 | Planned |
| 095. The Shape of a Learner | model families, capacity, inductive assumptions | Compare how different model families represent possible relationships and constrain learning. | 006, 022, 084, 091, 092, 094 | Planned |
| [096. The Examination Already Seen](manuscript/lessons/096-the-examination-already-seen.md) | data leakage, grouped data, prediction time | Identify information crossing an evaluation boundary and choose a split that matches the intended prediction task. | 027, 074, 091, 094 | Draft |
| 097. Tomorrow's Monastery | distribution change, monitoring, revalidation | Explain why past evaluation does not guarantee performance after the data-generating situation changes. | 006, 074, 076, 094, 096 | Planned |
| 098. The Confident Novice | calibration, thresholds, error costs | Distinguish confidence scores, calibrated probabilities, and decisions with unequal consequences. | 073, 076, 080, 087, 091, 094 | Planned |
| 099. The Speaking Machine | generative models, outputs, evidence | Evaluate a generated answer against its specification and supporting evidence while distinguishing generation from verification. | 001, 030, 050, 091, 094, 096, 098 | Planned |

## Part 12 · The Responsible Master

Bring correctness, reproducibility, usability, and responsibility together over the life of a system.

| Lesson | Subjects | Learning Outcome | Prerequisites | Status |
| --- | --- | --- | --- | --- |
| 100. The Untested Bridge | testing, properties, verification | Choose complementary checks and state what their results establish and leave unresolved. | 005, 030, 036, 045, 063 | Planned |
| 101. The Kept Manuscript | version control, reproducibility, dependencies | Preserve enough code, data, environment information, and procedure to reproduce a result. | 025, 027, 045, 064, 077, 100 | Planned |
| 102. The Broken Bowl | debugging, observability, failure analysis | Use observations and controlled changes to investigate a failure without confusing correlation with cause. | 030, 045, 067, 070, 079, 100 | Planned |
| 103. The Borrowed Key | authentication, authorization, least privilege | Separate identity from permission and identify a system's trust boundaries and required authorities. | 024, 027, 035, 065, 070 | Planned |
| 104. The Visible Gate | human-computer interaction, accessibility, feedback | Evaluate an interface against users' tasks and differing abilities and identify recoverable errors. | 001, 006, 012, 035, 080, 102 | Planned |
| 105. The Remembered Visitor | privacy, data minimization, retention | Justify collecting and keeping particular data in relation to a stated purpose and access policy. | 025, 027, 074, 096, 103 | Planned |
| 106. The Garden Kept | maintenance, documentation, change | Assess how an interface or dependency change affects users and maintainers over time. | 024, 035, 064, 101, 102, 104 | Planned |
| 107. The Price Borne by Others | ethical analysis, stakeholders, accountability | Identify affected people, conflicting values, and the distribution of benefits and burdens in a computational choice. | 001, 006, 079, 087, 090, 098, 104, 105 | Planned |
| 108. The Master Laid Down the Brush | integrated judgment, validation, limits | Present an inspectable computational proposal, its evidence, its limits, and a reasoned decision about whether to use it. | 054, 063, 071, 089, 097, 100, 101, 103, 104, 107 | Planned |
