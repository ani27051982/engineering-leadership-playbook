<!--
Engineering leadership playbook: the front page and index of every section.
Author: Animesh Kumar Dubey
-->

# Engineering leadership playbook: design docs, incidents, hiring and tech debt

[![Docs](https://github.com/ani27051982/engineering-leadership-playbook/actions/workflows/docs.yml/badge.svg?branch=main)](https://github.com/ani27051982/engineering-leadership-playbook/actions/workflows/docs.yml)
[![checker coverage](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/ani27051982/engineering-leadership-playbook/badges/docs.json)](https://github.com/ani27051982/engineering-leadership-playbook/actions/workflows/docs.yml)
![Markdown](https://img.shields.io/badge/Markdown-markdownlint-000000?logo=markdown&logoColor=white)
![MkDocs Material](https://img.shields.io/badge/MkDocs-Material%209.8-526CFE?logo=materialformkdocs&logoColor=white)
![Mermaid](https://img.shields.io/badge/Mermaid-diagrams-FF3670?logo=mermaid&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)

Author: Animesh Kumar Dubey

Practical guides for the parts of engineering leadership that decide whether systems and teams hold up: writing and reviewing design docs, running incidents and postmortems, hiring on evidence, and paying down technical debt. Each guide is written for a staff engineer or engineering manager who has to run the process next week: concrete steps, numbers, tables and checklists. Every section ships copy-ready templates and complete worked examples, and CI checks that the examples still fill every section their template requires.

> **Fictional setting.** The examples are set at **Northwind Ledger**, an invented payments company. The company, its systems, every person, incident (such as INC-3104), candidate (such as C-0412) and figure in this repository are made up for teaching. Any resemblance to real organisations, people or events is coincidental.

## Sections

| Section | Guides | What each guide gives you |
|---|---|---|
| [Design docs, ADRs and RFCs](design-docs/README.md) | 6 | A scoring test for when to write a doc; the template section by section; ADRs and the ADR log; the RFC process and review etiquette; a security, privacy, cost and operability checklist; two worked designs (an event-sourced ledger and an LLM gateway) |
| [Incidents](incidents/README.md) | 6 | Severity levels and roles; on-call and runbooks; status updates and timelines; blameless postmortems with a worked example; action items tracked to done; MTTA, MTTR and DORA and where they mislead |
| [Hiring](hiring/README.md) | 6 | Scorecards for Engineer, Senior, Staff and EM; loop design with a signal map; rubrics for coding, design, behavioural and leadership rounds; debriefs and calibration; reducing bias; interviewing when candidates use AI tools |
| [Tech debt](tech-debt/README.md) | 5 | Kinds of debt and how each charges interest; a debt register; ranking by cost of delay (CD3); getting time on the roadmap; migration and deprecation playbooks |

Where a guide touches a system design topic (event sourcing, idempotency, bulkheads, retries, load shedding, the strangler fig), it links to the runnable lesson in [engineering-tutorials](https://github.com/ani27051982/engineering-tutorials).

## Using the templates

Each section has a `templates/` folder with copy-ready Markdown and an `examples/` folder with filled-in versions.

| Section | Templates |
|---|---|
| Design docs | `design-doc`, `adr`, `adr-log`, `design-review-checklist` |
| Incidents | `status-update`, `incident-timeline`, `postmortem`, `runbook` |
| Hiring | `scorecard`, `interview-loop`, `interview-feedback`, `debrief` |
| Tech debt | `debt-register`, `migration-plan`, `deprecation-notice` |

To use one:

1. Copy the template into your own repository or wiki.
2. Delete its YAML front matter, which lists the `required_sections` for the checker.
3. Replace every `{{ hint }}` with your content. Keep the `##` headings: reviewers rely on finding the same sections in every document.

To add a worked example here, put it in the section's `examples/` folder, start it with a header comment that includes `Author: Animesh Kumar Dubey` and `template: <name>`, and list it in the section README. `make check` then verifies that every required section is present, non-empty and free of placeholders. See the [contributing guide](CONTRIBUTING.md) for the full rules.

## Running the checks

Requirements: Python 3.13 and Node.js 22.18 or later. The link checker, `lychee`, is optional locally (CI runs it).

```bash
make setup   # Python venv with requirements-dev.txt, and npm ci
make check   # lint + test + site: everything CI runs except the link check
make links   # lychee, if installed
```

| Target | What it runs |
|---|---|
| `make lint` | markdownlint-cli2, cspell, every Mermaid diagram rendered with mmdc, and `tools/check_templates.py` |
| `make test` | pytest for the checker with a 90% line coverage gate |
| `make site` | `mkdocs build --strict` with the Material theme |
| `make links` | lychee: internal links offline, then external links |

The "Docs" workflow runs the same checks on every push and pull request, publishes the checker's coverage badge, and uploads the built site as an artifact (the repository is private, so the site is not published to GitHub Pages).

## Repository layout

```text
design-docs/  incidents/  hiring/  tech-debt/
    NN-guide.md          numbered guides
    templates/*.md       copy-ready templates with required_sections front matter
    examples/*.md        worked examples, each naming its template
    README.md            section index
tools/
    check_templates.py   template, example, byline and index checker
    render_mermaid.mjs   renders every Mermaid block with mmdc
tests/                   pytest suite for the checker, with fixtures
docs/                    symlinks that let MkDocs build the site from the sections
```
