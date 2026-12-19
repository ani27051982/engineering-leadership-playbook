"""Regression test: the checker passes over the real playbook, with the expected shape.

Author: Animesh Kumar Dubey
"""
import subprocess
import sys

import check_templates as ct
from conftest import ROOT

SECTIONS = {"design-docs": 6, "incidents": 6, "hiring": 6, "tech-debt": 5}


def test_repository_passes_the_checker():
    report = ct.check(ROOT)
    assert report.errors == [], "\n".join(report.errors)


def test_repository_shape():
    report = ct.check(ROOT)
    assert report.counts["sections"] == len(SECTIONS)
    assert report.counts["guides"] == sum(SECTIONS.values())
    for section, guides in SECTIONS.items():
        assert len(list((ROOT / section).glob("[0-9][0-9]-*.md"))) == guides, section
        assert list((ROOT / section / "templates").glob("*.md")), section
        assert list((ROOT / section / "examples").glob("*.md")), section


def test_every_template_has_at_least_one_example():
    report = ct.check(ROOT)
    templates = {p.stem for p in ROOT.glob("*/templates/*.md")}
    used = {ct.declared_template(p.read_text(encoding="utf-8")) for p in ROOT.glob("*/examples/*.md")}
    assert report.errors == []
    assert templates - used == set(), f"templates without a worked example: {sorted(templates - used)}"


def test_command_line_entry_point():
    result = subprocess.run([sys.executable, str(ROOT / "tools" / "check_templates.py")],
                            capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr
    assert result.stdout.startswith("check_templates: OK (4 sections, 23 guides")
