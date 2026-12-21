# Project Instructions

## Purpose

Develop *The Zen of Computation*, subtitled *The Art of Thinking Computationally*, as one canonical manuscript supporting both a book and individual essays. The author is James P. Howard, II. The initial 108-lesson allocation is a working plan, not a completed manuscript.

## Authored Prose

- Use Howard Voice & Reasoning and its required reference materials when available. Read authentic supplied samples before drafting in the author's voice.
- Develop arguments through connected paragraphs, precise examples, and stated assumptions. Keep mathematical objects and their interpretation clear.
- Use Title Case headings without colon-joined authored titles. Avoid rhetorical question hooks, habitual em dashes, synthetic punchlines, and repeated contrast formulas.
- Preserve strong author wording. Do not invent personal experiences, beliefs, historical facts, citations, or traditional origins for the fictional koans.
- Treat each koan as original fiction followed by substantive teaching. Sources belong beside the claims they support and in Further Reading.

## Source Layout

- `curriculum.json` is the authoritative plan and metadata source.
- `manuscript/preface.md` and `manuscript/lessons/` hold the canonical prose.
- Every drafted lesson begins with its exact H1 title and has the H2 sections Koan, Commentary, Demonstration, Practice, Meditation, Further Reading, and Python Companion, in that order.
- Common Lisp is the primary language. Put its example and language-specific explanation in Practice; put the equivalent Python example and explanation in Python Companion at the end. Use the fenced language labels `common-lisp` and `python`.
- Keep each declared example file identical to its corresponding code block. Manifest schema version 2 declares both paths in `examples`, with `common-lisp` and `python` keys. Prefer deterministic examples with substantive assertions.
- A `### Reading the Result` subsection within Practice may hold shared interpretation. The blog exporter places this subsection after the language tabs so both sets of readers can see it.
- Blog publication uses the `--blog-tabs` export. Keep the language panels as Markdown directives so the website handles syntax highlighting and footnotes consistently. The website defaults to Common Lisp and provides an accessible Python selector; the book retains the Python Companion at the end.
- `OUTLINE.md` is generated from the manifest. Regenerate it rather than editing its tables manually.
- `build/` contains generated editions. Make prose changes in the source files.

## Editorial Status

The initial statuses are `planned` and `draft`. A draft is available for editorial review; the generated blog metadata preserves that status. Maintain the distinction between a proposed outline entry, a written draft, and an author's publication decision. Assign publication dates only as part of a requested publication task.

Use date-only publication values in `YYYY-MM-DD` format. Never include a time or timezone with a publication date, including in manuscript metadata and generated blog frontmatter.

## Verification

Run `python3 scripts/check.py` after relevant source, manifest, or example changes. It executes both language versions and requires Python 3 and SBCL; `SBCL` may name a specific SBCL executable. `--skip-examples` is an explicit structural-only check, not evidence that examples ran. Run `python3 scripts/build.py --html --epub --blog-tabs --outline OUTLINE.md` when validating all editions and Pandoc is available; omit `--html --epub` for a Markdown-only build. Inspect substantive mathematical, numerical, and empirical claims independently of successful execution.

Keep tooling small and directly useful to writing and reading. The initial repository has no Actions workflows or deployment system.
