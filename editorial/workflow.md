# Editorial Workflow

## Draft a Lesson

Begin with an entry in `curriculum.json`. Its objective should describe something the reader can explain, predict, or do, and its prerequisites should refer to earlier concepts. The existing allocation can change when the teaching warrants it; update the corresponding structural checks when changing the twelve-part, nine-lessons-per-part arrangement.

Write the canonical source at `manuscript/lessons/NNN-slug.md`, using the title recorded in the manifest. Give the lesson its six sections. The story introduces a consequential misunderstanding; the remaining sections establish the computational idea and let the reader work with it.

The initial essays are approximately 1,100–1,500 words of prose each. This is a working length, not a quota. Preserve enough explanation for a standalone reader while using the book's earlier lessons to support a coherent progression.

## Check the Argument and the Prose

Read the technical argument separately from the voice review. For the argument, check the specification, assumptions, arithmetic, units, denominators, boundary cases, and relationship between evidence and conclusion. Keep theoretical work counts distinct from measured running times. Keep a constructed demonstration distinct from an empirical estimate.

For the prose, read developed paragraphs and their transitions aloud. Remove repetitive restatement, formulaic contrasts, and explanatory sentences that merely announce the next sentence. Preserve precise technical nouns where changing them would make their referents less clear. Use Howard Voice & Reasoning and the author's supplied work as the writing references.

Verify sources independently. Cite original papers, official documentation, or teaching material from the people or institutions responsible for it. Do not infer that an executable example validates a historical claim or an entire asymptotic argument.

## Connect the Example

Put the runnable Python practice block in the lesson and copy that exact code to the manifest's `example` path. The checker enforces agreement. Include assertions about the claims the demonstration actually makes, then run:

```bash
python3 scripts/check.py
```

The checker also catches unlisted draft files, mismatched titles, missing sections, duplicate identifiers, and prerequisites that refer forward in the book.

## Prepare Reading Copies

For Markdown and the GitHub-readable outline:

```bash
python3 scripts/build.py --outline OUTLINE.md
```

For Markdown, HTML, and EPUB with Pandoc installed:

```bash
python3 scripts/build.py --html --epub --outline OUTLINE.md
```

Inspect the assembled reading copy, particularly equations, tables, code, footnotes, and chapter transitions. The build omits planned chapters, preserves the intended lesson numbers, and states that the manuscript is incomplete. The full plan remains in the outline.

## Prepare an Individual Post

Generated posts appear in `build/posts/`. They contain the same lesson text with a metadata header for the title, description, author, series, lesson, part, tags, and draft status. They do not receive a publication date automatically.

Adapt the export metadata to the destination site's schema when a publication is requested. Rebuild after source corrections. Record the resulting publication URL and any site-specific changes in an editorial note so future revisions can be traced to the canonical manuscript.

## Initial Next Batch

The next useful continuous sequence is lessons 002–009, completing the question, logic, modeling, function, state, and execution foundations. In parallel, complete lessons 037, 038, 041, 042, 043, and 045, filling out the already defined Part V. Choose a publication sequence after reviewing the six initial drafts; book order and publication order can differ.
