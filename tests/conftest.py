"""Shared pytest fixtures for the checker tests.

Author: Animesh Kumar Dubey
"""
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(ROOT / "tools"))


@pytest.fixture
def good_tree(tmp_path: Path) -> Path:
    """A writable copy of the good fixture tree, for tests that break one rule."""
    target = tmp_path / "repo"
    shutil.copytree(FIXTURES / "good", target)
    return target
