# Docs checks for the engineering leadership playbook. CI runs the same targets.
# Author: Animesh Kumar Dubey
#
#   make setup   Python venv (.venv) with requirements-dev.txt, and npm ci
#   make lint    markdownlint, cspell, Mermaid render, template checker
#   make test    pytest for the checker, with the 90% coverage gate
#   make links   lychee: internal links offline, then external links
#   make site    mkdocs build --strict into site/
#   make check   lint + test + site
#
# Use another interpreter with: make check PYTHON=/path/to/python

VENV ?= .venv
PYTHON ?= $(VENV)/bin/python
COVERAGE_MIN ?= 90
export NO_MKDOCS_2_WARNING := 1
LINK_INPUTS = "*.md" "design-docs/**/*.md" "incidents/**/*.md" "hiring/**/*.md" "tech-debt/**/*.md"

.PHONY: setup lint test links site check clean

setup:
	@command -v $(PYTHON) >/dev/null 2>&1 || python3 -m venv $(VENV)
	$(PYTHON) -m pip install -r requirements-dev.txt
	npm ci

lint:
	npx markdownlint-cli2
	npx cspell --no-progress "**/*.md" "tools/**"
	node tools/render_mermaid.mjs
	$(PYTHON) tools/check_templates.py

test:
	$(PYTHON) -m pytest --cov=tools --cov-report=xml --cov-report=term-missing --cov-fail-under=$(COVERAGE_MIN)

links:
	@command -v lychee >/dev/null 2>&1 || { echo "lychee is not installed; CI runs the link check."; exit 1; }
	lychee --config lychee.toml --offline $(LINK_INPUTS)
	lychee --config lychee.toml --scheme https --scheme http $(LINK_INPUTS)

site:
	$(PYTHON) -m mkdocs build --strict

check: lint test site

clean:
	rm -rf site .pytest_cache .coverage coverage.xml .coverage-badges
