# Curriculum Notes

## Provenance and Status

The twelve part titles and broad subject allocations were recovered from the December 17, 2026 planning discussion. That discussion supplied a complete nine-lesson sequence for Part V, numbered 037–045. Those titles and subjects are preserved in the working outline. The other lesson titles, learning objectives, prerequisites, and allocations in `curriculum.json` are new editorial proposals developed while initializing this repository. They remain open to revision.

The initial collection has six complete first drafts. A `draft` status means that a lesson has prose, an executable example, exercises, and sources. It does not mean that the author has approved it for publication. A `planned` status identifies an outline entry; it is not an unwritten chapter presented as finished work.

## Audience and Scope

The project is a progressive introduction to computer science through computational koans. Readers should have ordinary arithmetic and basic algebra. Programming concepts are introduced as tools for reasoning. Examples should explain their representations and operations before depending on language-specific knowledge. Optional technical notes can support greater depth without making calculus, probability theory, or programming fluency prerequisites for the opening lessons.

The shared manuscript supports both individual essays and a book. A later essay must provide the local explanation its central example requires even when the book sequence introduces the idea earlier. The prerequisite lists describe the book's intended conceptual progression, not a demand to read every earlier lesson before trying an individual essay.

## Changes Following the Curriculum Review

- Parts I–IV now explicitly include state, execution, types, references, interfaces, and contracts.
- Part III includes persistence, schemas, queries, indexing, relationships, and provenance. Part VIII returns to transactions under concurrent work and failure.
- Basic counting and probability appear in lesson 018 before information and average-case examples need them. Part IX develops inference, sampling, simulation, and entropy more fully.
- Part V retains its complete recovered sequence, including constants, crossover points, amortized analysis, and measurement.
- Part VI distinguishes computability, computational expense, restricted instances, approximations, and altered guarantees. Exhaustive enumeration is not presented as a proof of an inherent lower bound.
- Part VII separates representation error, conditioning, stability, convergence, and stopping criteria.
- Part VIII begins with platforms and operating-system services before shared state, communication, transactions, and agreement. The systems section remains the first candidate for additional space if its nine-lesson allocation proves too restrictive.
- Part XI treats leakage, evaluation, distribution change, and calibration as named subjects.
- Correctness, reproducibility, consequences, and responsibility recur throughout. Part XII integrates these practices with usability, accessibility, privacy, authority, and maintenance.

The [ACM/IEEE-CS/AAAI CS2023 knowledge areas](https://csed.acm.org/knowledge-areas/) were used as a coverage comparison. The project makes no claim to replace a complete undergraduate curriculum. Numerical analysis, computational limitations, and optimization retain substantial space because they support the book's central purpose of developing computational judgment.

## Lesson Allocation

The initial manifest assigns nine lessons to each of twelve parts. This makes the proposed 108-lesson scope concrete enough to review. The allocation is provisional. Stable identifiers currently reflect the planned book order; when changing that order, update the manifest, source filenames, prerequisites, reading links, and generated outline together.

Each entry specifies a subject, a learning objective, and earlier prerequisites. Before expanding an entry, identify the misunderstanding the lesson addresses, the demonstration that can make it visible, and the task a reader should be able to complete afterward. Combine overlapping entries or expand crowded ones when the teaching requires it.

Two transitions need particular attention when drafting. Lesson 041 uses average-case reasoning before the fuller treatment of expectation in 075, so it must introduce the small amount of probability it needs. Lesson 084 can explain local improvement using a picture and finite changes; any derivative or gradient notation needs a local introduction or an optional technical note. Neither transition should quietly add a new prerequisite for the book's intended reader.

## Initial Reading Sequence

The first six drafts are a deliberate sample across the book:

1. **001 — The Unfinished Question** introduces specification and assumptions.
2. **039 — The Gift of a Faster Machine** separates hardware speed from growth in work.
3. **040 — The Hidden Loop** makes the cost of a helper operation visible.
4. **044 — The Dogmatic Novice** examines finite crossover points and cost models.
5. **055 — The Bowl That Would Not Fill** introduces finite numerical representation.
6. **096 — The Examination Already Seen** examines the boundary of a predictive evaluation.

This sequence is an editorial reading order, with no publication dates assigned. A useful next writing batch would complete the opening conceptual foundations and the remaining Part V lessons. That would create two continuous sections while retaining the standalone numerical and learning essays.

## Source and Example Policy

Use primary sources where available: original papers, official documentation, and authors' or universities' teaching material. Put citations beside the claims they support and include readable source descriptions. Distinguish invented demonstrations, analytical calculations, measured results, and historical claims.

Common Lisp is the primary language in Practice. The equivalent Python version belongs in Python Companion at the end of each lesson; website exports present the two versions in tabs. Each code block also belongs in its declared `examples/` file, and the checker requires exact agreement between the standalone program and the text. This small duplication makes examples convenient to run while preventing unnoticed divergence. Both versions must test substantive claims from the prose. Build products are derived from the manuscript and should be regenerated after editing.

The koans are original fiction. Do not attribute them to historical teachers or treat a fictional monastery as evidence about Buddhist practice. Any future historical discussion needs its own sources.
