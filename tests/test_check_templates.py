"""Unit tests for tools/check_templates.py, using the good and broken fixture trees.

Author: Animesh Kumar Dubey
"""
from pathlib import Path

import pytest

import check_templates as ct
from conftest import FIXTURES

GOOD = FIXTURES / "good"
BROKEN = FIXTURES / "broken"


def errors_for(root: Path) -> list[str]:
    return ct.check(root).errors


# --- helpers -------------------------------------------------------------


@pytest.mark.parametrize("raw, expected", [
    ("Goals and non-goals", "goals and non-goals"),
    ("  Next   steps: ", "next steps"),
    ("IMPACT", "impact"),
])
def test_normalise(raw, expected):
    assert ct.normalise(raw) == expected


def test_strip_code_blanks_fenced_blocks_and_keeps_line_count():
    text = "a\n```text\n## inside\n~~~\nstill inside\n```\nb\n~~~\n```\n~~~\nc"
    lines = ct.strip_code(text)
    assert len(lines) == len(text.splitlines())
    assert lines[0] == "a" and lines[6] == "b" and lines[10] == "c"
    assert "## inside" not in lines and "still inside" not in lines


def test_sections_of_ignores_code_and_comments_and_stops_at_h1():
    text = (
        "# Title\n\n## One\nbody one\n### Sub\nsub body\n"
        "```\n## Fake\n```\n<!--\n## Hidden\n-->\n"
        "# Another title\nnot in any section\n## Two\nbody two\n## One\nsecond copy\n"
    )
    found = ct.sections_of(text)
    assert set(found) == {"one", "two"}
    assert "body one" in found["one"] and "sub body" in found["one"]
    assert "not in any section" not in found["one"]
    assert "second copy" not in found["one"]
    assert found["two"].strip() == "body two"


def test_sections_of_last_section_runs_to_end():
    assert ct.sections_of("## Only\nlast line")["only"] == "last line"


@pytest.mark.parametrize("body, expected", [
    ("text", True),
    ("\n<!-- a comment -->\n\n", False),
    ("### Sub-heading only\n", False),
    ("### Sub\n- item\n", True),
    ("", False),
    ("| Check | Answer |\n|---|---|\n| | |\n", False),
    ("| Check | Answer |\n|:--|--:|\n| Backups | Yes |\n", True),
    ("- \n1.\n- [ ]\n\n---\n", False),
    ("- [ ] Rotate the key\n", True),
])
def test_has_content(body, expected):
    assert ct.has_content(body) is expected


@pytest.mark.parametrize("body, expected", [
    ("All done.", []),
    ("TODO later", ["TODO"]),
    ("TBD and FIXME and XXX", ["TBD", "FIXME", "XXX"]),
    ("Todo is fine in lower case; so is TODOS", []),
    ("Fill {{ name }} here", ["{{ name }}"]),
    ("Fill {{ a hint that\nruns over two lines }} here", ["{{ a hint that runs over two lines }}"]),
    ("Fill <team name> here", ["<team name>"]),
    ("Line<br>break and <sub>x</sub> and <kbd>K</kbd>", []),
    ("See <https://example.com/x> or <mailto:a@b.c>", []),
    ("Code `<service>` and `{{ x }}` and `TODO` is fine", []),
    ("```\n<placeholder> TODO\n```\n", []),
    ("<!-- TODO in a comment -->", []),
])
def test_placeholders(body, expected):
    assert ct.placeholders(body) == expected


def test_front_matter_variants():
    assert ct.front_matter("# no front matter") is None
    assert ct.front_matter("---\nkey: value\n---\nbody") == {"key": "value"}
    assert ct.front_matter("---\n- a list\n---\n") == {}


def test_declared_template():
    assert ct.declared_template("<!--\nAuthor: x\ntemplate: runbook\n-->\n# T") == "runbook"
    assert ct.declared_template("---\na: 1\n---\n<!-- template: adr -->") == "adr"
    assert ct.declared_template("<!-- Author: x -->\n# T\ntemplate: runbook") is None
    assert ct.declared_template("# T\n<!-- template: runbook -->") is None


def test_linked_targets():
    text = ("[a](01-a.md) [b](./templates/b.md#x) [c](https://example.com/c.md) "
            "[d](<examples/d.md> \"title\") [e](#anchor-only)")
    assert ct.linked_targets(text) == {"01-a.md", "templates/b.md", "examples/d.md"}


def test_rel_falls_back_for_paths_outside_root(tmp_path):
    assert ct._rel(Path("/elsewhere/file.md"), tmp_path) == "/elsewhere/file.md"


# --- the good tree -------------------------------------------------------


def test_good_tree_passes_with_counts():
    report = ct.check(GOOD)
    assert report.errors == []
    assert report.counts == {"sections": 1, "guides": 1, "templates": 1, "examples": 1}


def test_main_ok(capsys):
    assert ct.main(["--root", str(GOOD)]) == 0
    out = capsys.readouterr().out
    assert "check_templates: OK (1 sections, 1 guides, 1 templates, 1 examples)" in out


# --- the broken tree -----------------------------------------------------


EXPECTED_BROKEN = [
    "beta/01-first-guide.md: missing the byline",
    "beta/README.md: missing the byline",
    "beta/README.md: index does not link to '02-second-guide.md'",
    "beta/README.md: index does not link to 'templates/report.md'",
    "beta/README.md: index does not link to 'examples/no-template.md'",
    "beta/templates/bad-list.md: 'required_sections' must be a non-empty list of headings",
    "beta/templates/bad-yaml.md: front matter is not valid YAML",
    "beta/templates/no-front-matter.md: template has no YAML front matter",
    "beta/templates/report.md: template lost its required section '## Owner'",
    "gamma/README.md: section has no README.md index",
    "gamma/templates/report.md: template name 'report' is already used by beta/templates/report.md",
    "beta/examples/missing-and-empty.md: section '## Summary' is empty",
    "beta/examples/missing-and-empty.md: missing section '## Details' required by template 'report'",
    "beta/examples/missing-and-empty.md: section '## Owner' still has placeholders: <team name>, TODO, {{ name }}",
    "beta/examples/no-comment.md: example does not name its template",
    "beta/examples/no-template.md: example does not name its template",
    "beta/examples/unknown-template.md: example names unknown template 'does-not-exist'",
]


@pytest.mark.parametrize("expected", EXPECTED_BROKEN)
def test_broken_tree_reports(expected):
    errors = errors_for(BROKEN)
    assert any(error.startswith(expected) for error in errors), "\n".join(errors)


def test_broken_tree_reports_nothing_unexpected():
    errors = errors_for(BROKEN)
    unexpected = [e for e in errors
                  if not any(e.startswith(x) for x in EXPECTED_BROKEN)
                  and "index does not link to" not in e]
    assert unexpected == []


def test_main_reports_problems_and_fails(capsys):
    assert ct.main(["--root", str(BROKEN)]) == 1
    err = capsys.readouterr().err
    assert "check_templates: 23 problem(s) in 2 sections, 3 guides, 5 templates, 4 examples" in err


def test_main_rejects_missing_root(tmp_path, capsys):
    assert ct.main(["--root", str(tmp_path / "nope")]) == 2
    assert "is not a directory" in capsys.readouterr().err


def test_empty_root_has_no_sections(tmp_path):
    (tmp_path / "notes").mkdir()
    (tmp_path / "notes" / "readme.md").write_text("# not a guide\n")
    errors = errors_for(tmp_path)
    assert len(errors) == 1 and "no sections found" in errors[0]


# --- single-rule breakages of the good tree -------------------------------


def test_symlinked_and_hidden_folders_are_not_sections(good_tree):
    (good_tree / "mirror").symlink_to(good_tree / "alpha", target_is_directory=True)
    hidden = good_tree / ".hidden"
    hidden.mkdir()
    (hidden / "01-x.md").write_text("# no byline\n")
    report = ct.check(good_tree)
    assert report.errors == [] and report.counts["sections"] == 1


def test_example_losing_a_section_fails(good_tree):
    path = good_tree / "alpha" / "examples" / "filled.md"
    path.write_text(path.read_text().replace("## impact", "## Effects"))
    assert errors_for(good_tree) == [
        "alpha/examples/filled.md: missing section '## Impact' required by template 'check'"]


def test_example_with_placeholder_fails(good_tree):
    path = good_tree / "alpha" / "examples" / "filled.md"
    path.write_text(path.read_text().replace("Expand the volume.", "Expand the volume. TBD"))
    assert errors_for(good_tree) == [
        "alpha/examples/filled.md: section '## Next steps:' still has placeholders: TBD"]


@pytest.mark.parametrize("old, new, shown", [
    ("# Check: disk space", "# Check: {{ name }}", "{{ name }}"),
    ("## Alert\n", "| Date | <date> |\n\n## Alert\n", "<date>"),
    ("1. Expand the volume.\n", "1. Expand the volume.\n\n## Extra section\n\nTODO\n", "TODO"),
])
def test_placeholder_outside_the_required_sections_fails(good_tree, old, new, shown):
    path = good_tree / "alpha" / "examples" / "filled.md"
    text = path.read_text()
    assert text.count(old) == 1
    path.write_text(text.replace(old, new))
    assert errors_for(good_tree) == [
        f"alpha/examples/filled.md: text outside the required sections still has placeholders: {shown}"]


def test_example_section_with_an_unfilled_table_fails(good_tree):
    path = good_tree / "alpha" / "examples" / "filled.md"
    path.write_text(path.read_text().replace(
        "1. Expand the volume.\n", "| Step | Owner |\n|---|---|\n| | |\n"))
    assert errors_for(good_tree) == ["alpha/examples/filled.md: section '## Next steps:' is empty"]


def test_template_losing_a_section_fails(good_tree):
    path = good_tree / "alpha" / "templates" / "check.md"
    path.write_text(path.read_text().replace("## Impact", "## Effect"))
    assert errors_for(good_tree) == [
        "alpha/templates/check.md: template lost its required section '## Impact'"]


def test_template_list_with_blank_entry_fails(good_tree):
    path = good_tree / "alpha" / "templates" / "check.md"
    path.write_text(path.read_text().replace("  - Alert\n", "  - Alert\n  - '  '\n"))
    errors = errors_for(good_tree)
    assert "alpha/templates/check.md: 'required_sections' must be a non-empty list of headings" in errors


def test_guide_missing_byline_fails(good_tree):
    path = good_tree / "alpha" / "01-first-guide.md"
    path.write_text(path.read_text().replace("Author: Animesh Kumar Dubey", "Author: someone"))
    assert errors_for(good_tree) == [
        "alpha/01-first-guide.md: missing the byline 'Author: Animesh Kumar Dubey' in the first 15 lines"]


def test_byline_too_far_down_fails(good_tree):
    path = good_tree / "alpha" / "01-first-guide.md"
    path.write_text("# Title\n" + "\n" * 20 + "Author: Animesh Kumar Dubey\n")
    assert len(errors_for(good_tree)) == 1


def test_new_guide_not_in_index_fails(good_tree):
    (good_tree / "alpha" / "02-new.md").write_text("<!--\nAuthor: Animesh Kumar Dubey\n-->\n# New\n")
    assert errors_for(good_tree) == ["alpha/README.md: index does not link to '02-new.md'"]


def test_unnumbered_markdown_is_not_a_guide(good_tree):
    (good_tree / "alpha" / "notes.md").write_text("# scratch, no byline\n")
    assert errors_for(good_tree) == []
