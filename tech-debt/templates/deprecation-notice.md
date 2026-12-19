---
# Deprecation notice template: what consumers read when an API, library or service is retired.
# Author: Animesh Kumar Dubey
# Delete this front matter in your copy and put "template: deprecation-notice"
# in the header comment instead.
required_sections:
  - What is deprecated
  - Why
  - What to use instead
  - Timeline
  - What you need to do
  - Help
---

# Deprecation: {{ name of the thing being retired }}

## What is deprecated

{{ The exact API, endpoint, library version, flag or service, with the identifiers a consumer would search for. }}

## Why

{{ Two or three sentences, in terms of the consumer's benefit where possible. }}

## What to use instead

{{ The replacement, with a link to its docs and a before-and-after code snippet. }}

## Timeline

| Date | What happens |
|---|---|
| {{ YYYY-MM-DD }} | Announced; new usage blocked in code review |
| {{ YYYY-MM-DD }} | Warnings in logs and response headers |
| {{ YYYY-MM-DD }} | Brownouts: scheduled failures for short windows |
| {{ YYYY-MM-DD }} | Removed |

## What you need to do

{{ A checklist for a consumer team, with an effort estimate for the common case. }}

## Help

{{ Channel, office hours, the migration owner, and how to ask for an extension (who decides, what evidence is needed). }}
