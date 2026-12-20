#!/usr/bin/env python3
"""Validate the curriculum, canonical lessons, and runnable examples."""

import argparse
import ast
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ["Koan", "Commentary", "Demonstration", "Practice", "Meditation", "Further Reading"]


class ValidationError(ValueError):
    pass


def outside_fences(text):
    """Yield (line, is_outside_code) without treating code comments as headings."""
    fence = None
    for line in text.splitlines():
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        outside = fence is None
        if match:
            marker, rest = match.groups()
            if fence is None:
                fence = marker
                outside = False
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not rest.strip():
                fence = None
                outside = False
        yield line, outside


def python_blocks(text):
    return re.findall(r"^```python\s*\n(.*?)^```\s*$", text, re.M | re.S)


def validate(root=ROOT, run_examples=False):
    root = Path(root).resolve()
    try:
        data = json.loads((root / "curriculum.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValidationError(f"Cannot read curriculum.json: {exc}") from exc
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    def path_for(value, prefix, label):
        if not isinstance(value, str) or not value.startswith(prefix):
            errors.append(f"{label}: expected a relative path under {prefix}")
            return None
        path = (root / value).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            errors.append(f"{label}: missing file or path outside repository: {value}")
            return None
        return path

    if not isinstance(data, dict):
        raise ValidationError("curriculum.json must contain an object")
    require(data.get("schema_version") == 1, "Unsupported curriculum schema_version")
    require(data.get("target_lessons") == 108, "This edition requires target_lessons = 108")
    for field in ("title", "subtitle", "author"):
        require(isinstance(data.get(field), str) and bool(data[field].strip()), f"Missing {field}")
    parts = data.get("parts")
    if not isinstance(parts, list):
        raise ValidationError("parts must be a list")
    require(len(parts) == 12, "Expected twelve parts")
    ids, slugs, sources, examples, lessons = [], [], set(), [], []
    for number, part in enumerate(parts, 1):
        if not isinstance(part, dict):
            errors.append(f"Part {number} must be an object")
            continue
        require(part.get("number") == number, f"Part {number}: incorrect number or order")
        for field in ("title", "purpose"):
            require(isinstance(part.get(field), str) and bool(part[field].strip()), f"Part {number}: missing {field}")
        entries = part.get("lessons")
        if not isinstance(entries, list):
            errors.append(f"Part {number}: lessons must be a list")
            continue
        require(len(entries) == 9, f"Part {number}: expected nine lessons")
        for lesson in entries:
            if not isinstance(lesson, dict):
                errors.append(f"Part {number}: lesson must be an object")
                continue
            lessons.append(lesson)
            ident, slug = lesson.get("id"), lesson.get("slug")
            ids.append(ident)
            slugs.append(slug)
            label = f"Lesson {ident}"
            require(isinstance(ident, str) and bool(re.fullmatch(r"\d{3}", ident)), f"{label}: invalid id")
            require(isinstance(slug, str) and bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug)), f"{label}: invalid slug")
            for field in ("title", "objective"):
                require(isinstance(lesson.get(field), str) and bool(lesson[field].strip()), f"{label}: missing {field}")
            topics = lesson.get("topics")
            require(isinstance(topics, list) and bool(topics) and all(isinstance(x, str) and x.strip() for x in topics), f"{label}: topics must be nonempty strings")
            prerequisites = lesson.get("prerequisites")
            if not isinstance(prerequisites, list) or not all(isinstance(x, str) for x in prerequisites):
                errors.append(f"{label}: prerequisites must be a list of ids")
            else:
                require(len(prerequisites) == len(set(prerequisites)), f"{label}: duplicate prerequisites")
                for earlier in prerequisites:
                    require(isinstance(ident, str) and earlier < ident and earlier in ids[:-1], f"{label}: prerequisite {earlier} must be an earlier lesson")
            status = lesson.get("status")
            require(status in ("planned", "draft"), f"{label}: status must be planned or draft")
            if status == "planned":
                require(lesson.get("source") is None and lesson.get("example") is None, f"{label}: planned lessons must not declare source or example files")
                continue
            if status != "draft":
                continue
            source = path_for(lesson.get("source"), "manuscript/lessons/", label)
            if source is None:
                continue
            sources.add(source)
            require(source.name == f"{ident}-{slug}.md", f"{label}: source filename must match id and slug")
            text = source.read_text(encoding="utf-8")
            lines = [line for line, outside in outside_fences(text) if outside and line.strip()]
            require(bool(lines) and lines[0] == f"# {lesson.get('title')}", f"{label}: first heading must match title")
            headings = [line[3:] for line in lines if line.startswith("## ")]
            require(headings == SECTIONS, f"{label}: expected sections in order: {', '.join(SECTIONS)}")
            further = text.split("## Further Reading", 1)
            require(len(further) == 2 and "https://" in further[1], f"{label}: Further Reading needs a source link")
            if lesson.get("example") is not None:
                example = path_for(lesson["example"], "examples/", label)
                if example is not None:
                    code = example.read_text(encoding="utf-8")
                    try:
                        ast.parse(code, filename=str(example))
                    except SyntaxError as exc:
                        errors.append(f"{label}: example syntax error: {exc}")
                    require(any(block.strip() == code.strip() for block in python_blocks(text)), f"{label}: runnable example must match one Python code block exactly")
                    examples.append(example)
    require(ids == [f"{i:03d}" for i in range(1, 109)], "Lesson ids must appear once each, in order 001–108")
    require(len(slugs) == len(set(str(s) for s in slugs)), "Duplicate lesson slug")
    actual = {p.resolve() for p in (root / "manuscript/lessons").rglob("*.md")}
    for unlisted in sorted(actual - sources):
        errors.append(f"Unlisted lesson source: {unlisted.relative_to(root)}")
    require((root / "manuscript/preface.md").is_file(), "Missing manuscript/preface.md")
    if errors:
        raise ValidationError("\n".join(errors))
    if run_examples:
        for example in examples:
            try:
                result = subprocess.run([sys.executable, "-I", str(example)], cwd=root, capture_output=True, text=True, timeout=15)
            except subprocess.TimeoutExpired as exc:
                raise ValidationError(f"Example timed out: {example.relative_to(root)}") from exc
            if result.returncode:
                raise ValidationError(f"Example failed: {example.relative_to(root)}\n{result.stdout}\n{result.stderr}")
    return data, lessons, examples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-examples", action="store_true", help="Validate structure and code equality without executing examples")
    args = parser.parse_args()
    try:
        data, lessons, examples = validate(run_examples=not args.skip_examples)
    except ValidationError as exc:
        print(f"Validation failed:\n{exc}", file=sys.stderr)
        return 1
    drafts = sum(lesson["status"] == "draft" for lesson in lessons)
    verb = "checked" if args.skip_examples else "executed"
    print(f"Validated {len(data['parts'])} parts, {len(lessons)} lessons, {drafts} drafts; {verb} {len(examples)} examples.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
