#!/usr/bin/env python3
"""Assemble draft lessons into a book and unpublished blog exports."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from check import ROOT, ValidationError, lesson_sections, outside_fences, validate


def yaml_header(values):
    return "---\n" + "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in values.items()) + "\n---\n\n"


def omit_footnote_only_reading_headings(text):
    """Remove empty reading headings while preserving every definition line."""
    lines = text.splitlines(keepends=True)
    sections = [(index, line[3:]) for index, (line, outside) in enumerate(outside_fences(text))
                if outside and line.startswith("## ")]
    omitted = set()
    for position, (start, heading) in enumerate(sections):
        if heading != "Further Reading":
            continue
        end = sections[position + 1][0] if position + 1 < len(sections) else len(lines)
        found_note = False
        for line in lines[start + 1:end]:
            if not line.strip():
                continue
            if re.match(r"^ {0,3}\[\^[^\]]+\]:", line):
                found_note = True
            elif found_note and line.expandtabs(4).startswith("    "):
                # Indented continuation paragraphs belong to the note.
                continue
            else:
                # Keep prose, lists, code, and any unfamiliar Markdown form.
                break
        else:
            if found_note:
                omitted.add(start)
    return "".join(line for index, line in enumerate(lines) if index not in omitted)


def chapter_text(text, lesson):
    text = omit_footnote_only_reading_headings(text)
    lines = []
    for line, outside in outside_fences(text):
        if outside:
            # Independent posts may reuse labels such as [^1]. Namespace them
            # when combining chapters so the book keeps each chapter's notes.
            line = re.sub(r"\[\^([^\]]+)\]", lambda match: f"[^lesson-{lesson['id']}-{match[1]}]", line)
        if outside and re.match(r"^#{1,5} ", line):
            line = f"## {lesson['id']}. {lesson['title']}" if line.startswith("# ") else "#" + line
        lines.append(line)
    return "\n".join(lines).strip() + "\n"


def blog_body(text, tabs=False):
    """Prepare the canonical lesson for a post, optionally pairing languages.

    The tab form uses remark-directive containers. Keeping the contents as
    Markdown lets the destination site handle highlighting and footnotes once
    for the complete article. Its renderer supplies accessible tab behavior.
    """
    text = omit_footnote_only_reading_headings(text)
    if not tabs:
        return text.lstrip().split("\n", 1)[1].lstrip().rstrip() + "\n"
    sections = lesson_sections(text)
    companion = dict(sections)["Python Companion"]
    chunks = []
    for heading, body in sections:
        if heading == "Python Companion":
            continue
        chunks.append(f"## {heading}\n\n")
        if heading == "Practice":
            # Shared interpretation remains visible whichever language the
            # reader selects. Only language-specific teaching goes in panels.
            practice, separator, shared = body.partition("\n### Reading the Result\n")
            chunks.append(
                '::::code-tabs\n\n'
                ':::code-panel{language="common-lisp" label="Common Lisp"}\n\n'
                '### Common Lisp\n\n' + practice.rstrip() + '\n\n:::\n\n'
                ':::code-panel{language="python" label="Python"}\n\n'
                '### Python\n\n' + companion + '\n\n:::\n\n::::\n\n'
            )
            if separator:
                chunks.append("### Reading the Result\n\n" + shared.strip() + "\n\n")
        else:
            chunks.append(body + "\n\n")
    return "".join(chunks).rstrip() + "\n"


def generate_outline(root, output, data=None):
    """Write the complete plan, with source links relative to the destination."""
    root, output = Path(root), Path(output)
    if data is None:
        data, _, _ = validate(root)
    clean = lambda value: str(value).replace("|", "\\|").replace("\n", " ")
    rows = [f"# {data['title']}", "", f"*{data['subtitle']}*", "", "## Working Curriculum", "", "This is a provisional 108-lesson plan. Draft links open canonical manuscript sources; planned lessons have not yet been written. Lesson numbers describe book order, not publication dates.", ""]
    for part in data["parts"]:
        rows += [f"## Part {part['number']} · {part['title']}", "", part["purpose"], "", "| Lesson | Subjects | Learning Outcome | Prerequisites | Status |", "| --- | --- | --- | --- | --- |"]
        for lesson in part["lessons"]:
            title = clean(f"{lesson['id']}. {lesson['title']}")
            if lesson["source"]:
                relative = Path(os.path.relpath(root / lesson["source"], output.parent)).as_posix()
                title = f"[{title}]({relative})"
            rows.append(f"| {title} | {clean(', '.join(lesson['topics']))} | {clean(lesson['objective'])} | {', '.join(lesson['prerequisites']) or 'None'} | {lesson['status'].capitalize()} |")
        rows.append("")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(rows), encoding="utf-8")


def build(root, output, html=False, epub=False, outline=None, blog_tabs=False):
    data, lessons, _ = validate(root)
    pandoc = shutil.which("pandoc") if html or epub else None
    if (html or epub) and not pandoc:
        raise ValidationError("HTML and EPUB exports require Pandoc. Omit --html/--epub to build Markdown only.")
    output.mkdir(parents=True, exist_ok=True)
    posts = output / "posts"
    posts.mkdir(exist_ok=True)
    drafts = [lesson for lesson in lessons if lesson["status"] == "draft"]
    metadata = {key: data[key] for key in ("title", "subtitle", "author")}
    metadata["lang"] = "en-US"
    chunks = [yaml_header(metadata), "# Working Draft\n", f"This manuscript contains {len(drafts)} drafted lessons from a provisional plan of {data['target_lessons']}. Numbering follows the planned book sequence. Undrafted lessons and empty parts are omitted; the full plan appears in the separate curriculum outline. These chapters remain editorial drafts.\n", (root / "manuscript/preface.md").read_text(encoding="utf-8").strip() + "\n"]
    expected_posts = set()
    for part in data["parts"]:
        active = [lesson for lesson in part["lessons"] if lesson["status"] == "draft"]
        if not active:
            continue
        chunks += [f"# Part {part['number']} · {part['title']}\n", part["purpose"] + "\n"]
        for lesson in active:
            text = (root / lesson["source"]).read_text(encoding="utf-8")
            chunks.append(chapter_text(text, lesson))
            front = {"title": lesson["title"], "description": lesson["objective"], "author": data["author"], "series": data["title"], "lesson": lesson["id"], "part": part["number"], "draft": True, "tags": lesson["topics"]}
            body = blog_body(text, tabs=blog_tabs)
            filename = f"{lesson['id']}-{lesson['slug']}.md"
            expected_posts.add(filename)
            (posts / filename).write_text(yaml_header(front) + body.rstrip() + "\n", encoding="utf-8")
    for stale in posts.glob("*.md"):
        if re.match(r"^\d{3}-[a-z0-9-]+\.md$", stale.name) and stale.name not in expected_posts:
            stale.unlink()
    book = output / "zen-of-computation.md"
    book.write_text("\n".join(chunks), encoding="utf-8")
    generate_outline(root, output / "outline.md", data)
    if outline:
        generate_outline(root, outline, data)
    css = root / "styles/book.css"
    for enabled, suffix in ((html, "html"), (epub, "epub")):
        if not enabled:
            continue
        command = [pandoc, str(book), "--from=markdown", "--standalone", "--toc", "--mathml", f"--resource-path={root}", "--output", str(output / f"zen-of-computation.{suffix}")]
        if suffix == "html":
            command.append("--embed-resources")
        if css.is_file():
            command += ["--css", str(css)]
        subprocess.run(command, check=True, cwd=root)
    formats = ", ".join(["Markdown"] + (["HTML"] if html else []) + (["EPUB"] if epub else []))
    print(f"Built {formats} book, {len(drafts)} unpublished blog exports, and complete curriculum outline in {output}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", action="store_true", help="Also build a standalone HTML book with embedded CSS and MathML")
    parser.add_argument("--epub", action="store_true", help="Also build an EPUB book with MathML")
    parser.add_argument("--blog-tabs", action="store_true", help="Pair Common Lisp and Python in remark-directive tab containers in blog exports")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "build", help="Directory for generated editions (default: build/)")
    parser.add_argument("--outline", type=Path, help="Also write an outline at this repository-relative path, e.g. OUTLINE.md")
    args = parser.parse_args()
    output = args.output_dir if args.output_dir.is_absolute() else ROOT / args.output_dir
    outline = args.outline if not args.outline or args.outline.is_absolute() else ROOT / args.outline
    try:
        build(ROOT, output, args.html, args.epub, outline, args.blog_tabs)
    except (ValidationError, OSError, subprocess.CalledProcessError) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
