#!/usr/bin/env python3
"""Check the playbook's templates, worked examples, guides and section indexes.

Author: Animesh Kumar Dubey

Rules (see CONTRIBUTING.md for the reasons):

1. A section is a top-level folder that holds numbered guides (``NN-slug.md``).
2. Every Markdown file in a section (guides, README, templates, examples)
   carries the byline ``Author: Animesh Kumar Dubey`` in its first 15 lines.
3. A template is ``<section>/templates/<name>.md``. Its name is the file stem
   and must be unique across the repository. It opens with YAML front matter
   that lists ``required_sections``: the ``##`` headings every filled-in copy
   must keep. The template itself must contain each of those headings.
4. A worked example is ``<section>/examples/<file>.md``. Its header comment
   names the template it fills with a line ``template: <name>``. The example
   must contain every required heading of that template, each with a
   non-empty body (a table without a filled row counts as empty), and no
   leftover placeholders anywhere in the file (``TODO``, ``TBD``, ``FIXME``,
   ``XXX``, ``{{ like this }}`` or ``<like this>``). Templates write their
   hints in double braces so the hints stay visible on the site.
5. Each section README links to every guide, template and example in it.

Usage:
    python3 tools/check_templates.py            # check the repository
    python3 tools/check_templates.py --root DIR # check another tree

Exit status is 0 when every rule holds and 1 otherwise; each problem is
printed as ``path: message``.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import yaml

BYLINE = "Author: Animesh Kumar Dubey"
BYLINE_WINDOW = 15
GUIDE_RE = re.compile(r"^\d{2}-[a-z0-9-]+\.md$")
FRONT_MATTER_RE = re.compile(r"\A---[ \t]*\n(.*?\n)---[ \t]*\n", re.DOTALL)
HEADER_COMMENT_RE = re.compile(r"\A(?:---[ \t]*\n.*?\n---[ \t]*\n)?\s*<!--(.*?)-->", re.DOTALL)
TEMPLATE_DECL_RE = re.compile(r"^\s*template:\s*([A-Za-z0-9_-]+)\s*$", re.MULTILINE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
WORD_PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|XXX)\b")
ANGLE_RE = re.compile(r"<([^<>\n]+)>")
BRACE_RE = re.compile(r"\{\{[^{}]*\}\}")
TABLE_RULE_RE = re.compile(r"^\|?[ :|-]*-[ :|-]*\|?$")
LIST_MARKER_RE = re.compile(r"^(?:[-*+]|\d+[.)])(?:\s+|$)")
ALLOWED_TAGS = {"br", "br/", "br /", "sub", "/sub", "sup", "/sup", "kbd", "/kbd",
                "details", "/details", "summary", "/summary"}
LINK_RE = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")


@dataclass
class Report:
    """Collects problems and the counts shown in the summary line."""

    errors: list[str] = field(default_factory=list)
    counts: dict[str, int] = field(default_factory=lambda: {
        "sections": 0, "guides": 0, "templates": 0, "examples": 0})

    def add(self, path: Path, root: Path, message: str) -> None:
        self.errors.append(f"{_rel(path, root)}: {message}")


@dataclass
class Template:
    name: str
    path: Path
    required: list[str]


def _rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def normalise(heading: str) -> str:
    """Compare headings without case, extra spaces or a trailing colon."""
    return re.sub(r"\s+", " ", heading).strip().rstrip(":").strip().lower()


def strip_code(text: str) -> list[str]:
    """Return the lines of ``text`` with fenced code blocks blanked out."""
    out, in_fence, marker = [], False, ""
    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if match and (not in_fence or match.group(1) == marker):
            in_fence, marker = (not in_fence), match.group(1)
            out.append("")
            continue
        out.append("" if in_fence else line)
    return out


def sections_of(text: str) -> dict[str, str]:
    """Map each ``##`` heading (normalised) to the text under it.

    The body runs to the next heading of level 1 or 2. Headings inside fenced
    code are ignored. A repeated heading keeps its first body.
    """
    lines = strip_code(COMMENT_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text))
    raw = text.splitlines()
    found: dict[str, str] = {}
    current, body = None, []
    for index, line in enumerate(lines):
        match = HEADING_RE.match(line)
        if match and len(match.group(1)) <= 2:
            if current is not None and current not in found:
                found[current] = "\n".join(body)
            current = normalise(match.group(2)) if len(match.group(1)) == 2 else None
            body = []
        elif current is not None:
            body.append(raw[index] if index < len(raw) else line)
    if current is not None and current not in found:
        found[current] = "\n".join(body)
    return found


def has_content(body: str) -> bool:
    """True when the body has text of its own.

    Comments, sub-headings, rules, empty list items and a table's header,
    separator and blank rows do not count.
    """
    lines = [line.strip() for line in COMMENT_RE.sub("", body).splitlines()]
    for line, following in zip(lines, [*lines[1:], ""]):
        if line.startswith("#") or TABLE_RULE_RE.match(line):
            continue
        if "|" in line and "|" in following and TABLE_RULE_RE.match(following):
            continue
        if re.search(r"\w", LIST_MARKER_RE.sub("", line)):
            return True
    return False


def placeholders(body: str) -> list[str]:
    """Return leftover placeholders in a filled-in section."""
    text = "\n".join(strip_code(COMMENT_RE.sub("", body)))
    text = INLINE_CODE_RE.sub("", text)
    found = [m.group(1) for m in WORD_PLACEHOLDER_RE.finditer(text)]
    found += [re.sub(r"\s+", " ", m.group(0)) for m in BRACE_RE.finditer(text)]
    for match in ANGLE_RE.finditer(text):
        inner = match.group(1).strip()
        if inner.lower() in ALLOWED_TAGS or re.match(r"^(https?://|mailto:)", inner):
            continue
        found.append(f"<{inner}>")
    return found


def front_matter(text: str) -> dict | None:
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return None
    data = yaml.safe_load(match.group(1))
    return data if isinstance(data, dict) else {}


def find_sections(root: Path) -> list[Path]:
    sections = []
    for child in sorted(root.iterdir()):
        if child.is_dir() and not child.is_symlink() and not child.name.startswith("."):
            if any(GUIDE_RE.match(p.name) for p in child.glob("*.md")):
                sections.append(child)
    return sections


def check_byline(path: Path, root: Path, report: Report) -> None:
    head = path.read_text(encoding="utf-8").splitlines()[:BYLINE_WINDOW]
    if not any(BYLINE in line for line in head):
        report.add(path, root, f"missing the byline '{BYLINE}' in the first {BYLINE_WINDOW} lines")


def load_template(path: Path, root: Path, report: Report) -> Template | None:
    text = path.read_text(encoding="utf-8")
    try:
        meta = front_matter(text)
    except yaml.YAMLError as exc:
        report.add(path, root, f"front matter is not valid YAML ({exc.__class__.__name__})")
        return None
    if meta is None:
        report.add(path, root, "template has no YAML front matter with 'required_sections'")
        return None
    required = meta.get("required_sections")
    if not isinstance(required, list) or not required or not all(
            isinstance(item, str) and item.strip() for item in required):
        report.add(path, root, "'required_sections' must be a non-empty list of headings")
        return None
    present = sections_of(text)
    for heading in required:
        if normalise(heading) not in present:
            report.add(path, root, f"template lost its required section '## {heading}'")
    return Template(name=path.stem, path=path, required=list(required))


def declared_template(text: str) -> str | None:
    match = HEADER_COMMENT_RE.match(text)
    if not match:
        return None
    decl = TEMPLATE_DECL_RE.search(match.group(1))
    return decl.group(1) if decl else None


def check_example(path: Path, root: Path, templates: dict[str, Template], report: Report) -> None:
    text = path.read_text(encoding="utf-8")
    name = declared_template(text)
    if name is None:
        report.add(path, root, "example does not name its template ('template: <name>' in the header comment)")
        return
    template = templates.get(name)
    if template is None:
        report.add(path, root, f"example names unknown template '{name}'")
        return
    present = sections_of(text)
    outside = Counter(placeholders(text))
    for heading in template.required:
        body = present.get(normalise(heading))
        if body is None:
            report.add(path, root, f"missing section '## {heading}' required by template '{name}'")
            continue
        left = placeholders(body)
        outside.subtract(left)
        if not has_content(body):
            report.add(path, root, f"section '## {heading}' is empty")
        elif left:
            shown = ", ".join(sorted(set(left)))
            report.add(path, root, f"section '## {heading}' still has placeholders: {shown}")
    leftover = sorted(outside + Counter())
    if leftover:
        report.add(path, root, "text outside the required sections still has placeholders: "
                   + ", ".join(leftover))


def linked_targets(text: str) -> set[str]:
    targets = set()
    for match in LINK_RE.finditer(text):
        target = match.group(1).split("#", 1)[0]
        if target and "://" not in target:
            targets.add(target[2:] if target.startswith("./") else target)
    return targets


def check_index(section: Path, root: Path, expected: list[Path], report: Report) -> None:
    readme = section / "README.md"
    if not readme.is_file():
        report.add(readme, root, "section has no README.md index")
        return
    linked = linked_targets(readme.read_text(encoding="utf-8"))
    for path in expected:
        rel = path.relative_to(section).as_posix()
        if rel not in linked:
            report.add(readme, root, f"index does not link to '{rel}'")


def check(root: Path) -> Report:
    report = Report()
    root = root.resolve()
    sections = find_sections(root)
    if not sections:
        report.errors.append(f"{root.as_posix()}: no sections found (folders with NN-*.md guides)")
        return report

    templates: dict[str, Template] = {}
    examples: list[Path] = []
    for section in sections:
        report.counts["sections"] += 1
        guides = sorted(p for p in section.glob("*.md") if GUIDE_RE.match(p.name))
        section_templates = sorted((section / "templates").glob("*.md"))
        section_examples = sorted((section / "examples").glob("*.md"))
        report.counts["guides"] += len(guides)
        report.counts["templates"] += len(section_templates)
        report.counts["examples"] += len(section_examples)

        for path in [*guides, *section_templates, *section_examples]:
            check_byline(path, root, report)
        if (section / "README.md").is_file():
            check_byline(section / "README.md", root, report)
        check_index(section, root, [*guides, *section_templates, *section_examples], report)

        for path in section_templates:
            template = load_template(path, root, report)
            if template is None:
                continue
            if template.name in templates:
                other = _rel(templates[template.name].path, root)
                report.add(path, root, f"template name '{template.name}' is already used by {other}")
                continue
            templates[template.name] = template
        examples.extend(section_examples)

    for path in examples:
        check_example(path, root, templates, report)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="repository root to check (default: this repository)")
    args = parser.parse_args(argv)
    if not args.root.is_dir():
        print(f"error: {args.root} is not a directory", file=sys.stderr)
        return 2
    report = check(args.root)
    counts = report.counts
    summary = (f"{counts['sections']} sections, {counts['guides']} guides, "
               f"{counts['templates']} templates, {counts['examples']} examples")
    if report.errors:
        for error in report.errors:
            print(error, file=sys.stderr)
        print(f"check_templates: {len(report.errors)} problem(s) in {summary}", file=sys.stderr)
        return 1
    print(f"check_templates: OK ({summary})")
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
