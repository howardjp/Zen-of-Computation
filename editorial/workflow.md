# Editorial Workflow

## Draft a Lesson

Begin with an entry in `curriculum.json`. Its objective should describe something the reader can explain, predict, or do, and its prerequisites should refer to earlier concepts. The existing allocation can change when the teaching warrants it; update the corresponding structural checks when changing the twelve-part, nine-lessons-per-part arrangement.

Write the canonical source at `manuscript/lessons/NNN-slug.md`, using the title recorded in the manifest. Give the lesson its seven sections: Koan, Commentary, Demonstration, Practice, Meditation, Further Reading, and Python Companion. The story introduces a consequential misunderstanding; the remaining sections establish the computational idea and let the reader work with it.

The initial essays are approximately 1,100–1,500 words of prose each. This is a working length, not a quota. Preserve enough explanation for a standalone reader while using the book's earlier lessons to support a coherent progression.

## Check the Argument and the Prose

Read the technical argument separately from the voice review. For the argument, check the specification, assumptions, arithmetic, units, denominators, boundary cases, and relationship between evidence and conclusion. Keep theoretical work counts distinct from measured running times. Keep a constructed demonstration distinct from an empirical estimate.

For the prose, read developed paragraphs and their transitions aloud. Remove repetitive restatement, formulaic contrasts, and explanatory sentences that merely announce the next sentence. Preserve precise technical nouns where changing them would make their referents less clear. Use Howard Voice & Reasoning and the author's supplied work as the writing references.

Verify sources independently. Cite original papers, official documentation, or teaching material from the people or institutions responsible for it. Do not infer that an executable example validates a historical claim or an entire asymptotic argument.

## Connect the Example

Put the runnable Common Lisp block in Practice and the corresponding Python block in Python Companion at the end. Declare their files in the manifest's `examples` object, using `common-lisp` and `python` keys, and copy each block exactly to its declared file. The checker enforces agreement. Include assertions about the claims the demonstration actually makes, then run:

```bash
python3 scripts/check.py
```

The full check requires Python 3 and SBCL and executes both languages. Set `SBCL` to the desired executable path when necessary. `--skip-examples` performs structural checks only and reports that the programs were not executed. The checker also catches unlisted draft files, mismatched titles, missing sections, duplicate identifiers, and prerequisites that refer forward in the book.

Keep each language's syntax explanation with its program. Put any shared discussion of the result under `### Reading the Result` within Practice. This discussion stays in place in the book and appears below the language tabs in a blog export.

## Prepare Reading Copies

For Markdown and the GitHub-readable outline:

```bash
python3 scripts/build.py --outline OUTLINE.md
```

For Markdown, HTML, and EPUB with Pandoc installed:

```bash
python3 scripts/build.py --html --epub --blog-tabs --outline OUTLINE.md
```

Inspect the assembled reading copy, particularly equations, tables, code, footnotes, and chapter transitions. The build omits planned chapters, preserves the intended lesson numbers, and states that the manuscript is incomplete. The full plan remains in the outline.

## Prepare an Individual Post

Generate website posts with `python3 scripts/build.py --blog-tabs`. They appear in `build/posts/` with a metadata header for the title, description, author, series, lesson, part, tags, and draft status. They do not receive a publication date automatically.

The website export pairs the Common Lisp Practice material with Python Companion in `code-tabs` and `code-panel` Markdown directives. The website renderer supplies keyboard-accessible tabs with Common Lisp selected initially. Both panels should remain available when scripting is unavailable, and printed pages should include both versions. This arrangement leaves the canonical book source unchanged and lets the site's existing Markdown pipeline resolve citations, equations, and syntax highlighting for the complete post.

Adapt the export metadata to the destination site's schema when a publication is requested. Rebuild after source corrections. A lesson may have optional `publication` metadata recording its requested date, URL, and state; this does not itself publish the draft or change the generated post's conservative `draft: true` setting. Record any site-specific changes in an editorial note so future revisions can be traced to the canonical manuscript.

## Initial Next Batch

The next useful continuous sequence is lessons 002–009, completing the question, logic, modeling, function, state, and execution foundations. In parallel, complete lessons 037, 038, 041, 042, 043, and 045, filling out the already defined Part V. Choose a publication sequence after reviewing the six initial drafts; book order and publication order can differ.
