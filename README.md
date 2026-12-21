# The Zen of Computation

*The Art of Thinking Computationally*

James P. Howard, II

This repository holds the shared manuscript for a book and a series of essays about thinking computationally. Each lesson begins with an original computational koan and develops the idea through explanation, a worked demonstration, a small program, and exercises. The subjects range from specifying a problem to understanding computational limits, numerical error, distributed systems, learning, and responsibility.

## Read the Manuscript

The initial collection contains **six complete first drafts and a preface**, supported by a **working plan of 108 lessons in twelve parts**. The plan is provisional. Drafted lessons are linked below; planned lessons are identified explicitly in the outline.

Start with the [preface](manuscript/preface.md), then read the draft lessons in their intended book order:

| Lesson | Draft | Subject |
| --- | --- | --- |
| 001 | [The Unfinished Question](manuscript/lessons/001-the-unfinished-question.md) | Specifications, constraints, and an answer that can be checked |
| 039 | [The Gift of a Faster Machine](manuscript/lessons/039-the-gift-of-a-faster-machine.md) | Growth rates and what a fixed hardware speedup buys |
| 040 | [The Hidden Loop](manuscript/lessons/040-the-hidden-loop.md) | Work concealed inside a helper operation |
| 044 | [The Dogmatic Novice](manuscript/lessons/044-the-dogmatic-novice.md) | Constants, crossover points, and finite workloads |
| 055 | [The Bowl That Would Not Fill](manuscript/lessons/055-the-bowl-that-would-not-fill.md) | Floating-point representation and comparison policies |
| 096 | [The Examination Already Seen](manuscript/lessons/096-the-examination-already-seen.md) | Data leakage and the boundary of an evaluation |

The gaps are positions for unwritten lessons. Each existing essay supplies the explanation needed for its own example.

- [Complete working outline](OUTLINE.md), including subjects, learning outcomes, prerequisites, and draft status.
- [Curriculum notes](editorial/curriculum-notes.md), recording the outline's provenance, the recent review, and the next writing priorities.
- [Editorial workflow](editorial/workflow.md), covering drafting, checking, and preparing editions.

## One Manuscript, Several Editions

Edit the lesson files in `manuscript/lessons/`. Their titles, order, subjects, prerequisites, and status are recorded in `curriculum.json`. The assembly script creates the book and individual blog exports from those same files.

When a Further Reading section contains only footnote definitions, exports omit its empty heading and preserve the notes; sections with visible reading recommendations retain their headings.

Common Lisp is the primary language in the manuscript. Each lesson keeps an equivalent Python version in a **Python Companion** section at the end. Website posts combine the language-specific explanations and programs in a tab box, with Common Lisp selected first and Python available beside it. Shared interpretation stays below the tabs.

The blog exports carry `draft: true` and have no publication dates. Building an edition prepares files for review; there is no deployment or publishing step in the build.

## Check and Build

Python 3 runs the tooling and produces Markdown. The complete example check also requires [SBCL](https://www.sbcl.org/), a Common Lisp implementation. Pandoc is additionally required for HTML and EPUB.

```bash
python3 scripts/check.py
python3 scripts/build.py --outline OUTLINE.md
```

To also prepare a standalone HTML book and an EPUB:

```bash
python3 scripts/build.py --html --epub --blog-tabs --outline OUTLINE.md
```

The build produces:

| Output | Purpose |
| --- | --- |
| `build/zen-of-computation.md` | Assembled working manuscript |
| `build/zen-of-computation.html` | Standalone reading copy, when requested |
| `build/zen-of-computation.epub` | Ebook reading copy, when requested |
| `build/posts/` | Individual Markdown posts with draft metadata; `--blog-tabs` pairs their language examples |
| `build/outline.md` | Complete working curriculum |
| `OUTLINE.md` | Repository reading copy of the curriculum, when requested |

The HTML edition embeds its styles and uses native MathML for equations. Generated editions are kept out of version control; `OUTLINE.md` is retained so the full plan is readable on GitHub.

The checker verifies the manifest, lesson order, prerequisites, source files, headings, and example correspondence. It also executes both language versions of all six initial examples, including their assertions. Set `SBCL` to an executable path if it is not available as `sbcl`. For a structural check without running either language, use `python3 scripts/check.py --skip-examples`; the output identifies that limited check. These checks support editorial review; the mathematical arguments and interpretation of the results still need to be read.

The `--blog-tabs` option emits `code-tabs` and `code-panel` Markdown directives. A destination website must render those directives and provide the tab interaction. This export does not require Pandoc. Without that option, individual posts retain the book's section order and Python Companion.

## Working on a Lesson

Each lesson has seven sections: **Koan, Commentary, Demonstration, Practice, Meditation, Further Reading, and Python Companion**. Practice introduces the Common Lisp example. Python Companion supplies the corresponding Python program at the end. Each program also appears in its declared file under `examples/`, and the checker requires exact agreement with its code block in the lesson. A `### Reading the Result` subsection within Practice holds any shared interpretation that should remain visible below the website's language selector.

New drafts should make their assumptions explicit, cite primary sources, and give the reader something to explain, predict, or do. The next writing batch should develop the opening foundations and finish the remaining lessons in Part V, creating continuous sections around the initial sample.

Copyright © 2026 James P. Howard, II.
