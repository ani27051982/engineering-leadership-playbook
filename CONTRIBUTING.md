<!--
Contributing guide: how guides, templates and examples are written and checked.
Author: Animesh Kumar Dubey
-->

# How the playbook is built

Author: Animesh Kumar Dubey

Every section follows the same shape, so a reader can open any folder and know where things are, and CI can check the parts that tend to rot.

## A section folder

```text
<section>/
├── README.md              index: links every guide, template and example
├── 01-<slug>.md           numbered guides
├── templates/<name>.md    copy-ready templates
└── examples/<file>.md     filled-in examples, each naming its template
```

## Guides

1. A header comment saying what the guide is for, with `Author: Animesh Kumar Dubey`, then the title and a byline line `Author: Animesh Kumar Dubey`.
2. Written for someone who will run the process next week: steps, numbers, tables and a closing checklist. No filler.
3. Examples come from Northwind Ledger, the fictional company. Never use real colleagues, candidates, companies' incidents or the author's own history.
4. Use they/them for fictional people unless the example needs otherwise; prefer roles ("the incident commander") in analysis.
5. Mermaid diagrams where a flow, a ladder or a process is clearer drawn than described.
6. Link to [engineering-tutorials](https://github.com/ani27051982/engineering-tutorials) lessons only where the folder exists there.
7. End with a "Next:" link to the following guide, except the last guide in a section.

## Templates

A template starts with YAML front matter whose comments carry the header and author, and whose `required_sections` lists the `##` headings every filled-in copy must keep:

```yaml
---
# Runbook template: one runbook per alert, linked from the alert itself.
# Author: Animesh Kumar Dubey
required_sections:
  - Alert
  - Impact
---
```

Hints are written as `{{ like this }}` so that they stay visible on the rendered site (angle brackets would be swallowed as HTML). The template's name is its file name without `.md`, and it must be unique across the repository.

## Worked examples

An example starts with a header comment that names its template:

```markdown
<!--
Worked example of a runbook: payout service connection pool saturation.
Author: Animesh Kumar Dubey
template: runbook
Fictional: the company, systems, commands and numbers are invented for teaching.
-->
```

It must contain every required heading of that template, each with real content (text other than comments, sub-headings, blank list items and tables with no filled row), and the whole file must be free of leftover placeholders: `TODO`, `TBD`, `FIXME`, `XXX`, `{{ ... }}` or `<...>`. Placeholders inside code spans and code blocks are allowed, for example a command that takes `--region <region>`.

## What `make check` verifies

| Check | Tool | Fails when |
|---|---|---|
| Markdown style | markdownlint-cli2 (`.markdownlint-cli2.jsonc`) | Style rules are broken |
| Spelling | cspell (`cspell.json`, `project-words.txt`) | An unknown word appears; add real names and terms to `project-words.txt` |
| Diagrams | `tools/render_mermaid.mjs` with mmdc | Any Mermaid block fails to render |
| Structure | `tools/check_templates.py` | A byline is missing, a section README misses a link, a template loses a required section, or an example leaves one out or empty, or keeps a placeholder anywhere |
| Checker tests | pytest with `--cov-fail-under=90` | A test fails or line coverage of `tools/` falls below 90% |
| Site | `mkdocs build --strict` | A page has a broken internal link or the build warns |
| Links (CI, or `make links`) | lychee | An internal link is broken, or an external link fails after retries |

## Adding a page

1. Write the guide, template or example following the rules above.
2. Link it from the section README.
3. Run `make check` and fix what it reports. New proper nouns go in `project-words.txt`.
4. Open a pull request; the "Docs" workflow runs the same checks and the link check.

## Files and comments

Every file that allows comments starts with a short header naming what it is for and `Author: Animesh Kumar Dubey`. Versions are pinned (actions by major version, Python and npm packages exactly) so the checks behave the same next year.
