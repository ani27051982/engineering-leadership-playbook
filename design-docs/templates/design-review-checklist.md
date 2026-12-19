---
# Design review checklist template: one filled copy per reviewed design doc.
# Author: Animesh Kumar Dubey
# Copy next to the design doc, delete this front matter and put
# "template: design-review-checklist" in the header comment instead.
required_sections:
  - Review details
  - Security
  - Privacy
  - Cost
  - Operability
  - Verdict
---

# Design review: {{ design doc name }}

## Review details

| Field | Value |
|---|---|
| Design doc | {{ link }} |
| Reviewer | {{ name, the concern you cover }} |
| Date | {{ YYYY-MM-DD }} |
| Time spent | {{ minutes }} |

## Security

Answer each line with Yes, No or N/A, and a note for every No.

| Check | Answer | Note |
|---|---|---|
| New entry points (APIs, queues, webhooks) are authenticated and authorised | | |
| Secrets come from the secret store, are rotated, and never reach logs | | |
| Input from users, partners and models is validated at the boundary | | |
| The blast radius of a stolen credential is stated and limited | | |
| Dependencies and vendors went through the security review | | |

## Privacy

| Check | Answer | Note |
|---|---|---|
| Personal data fields are listed, with their classification | | |
| Data is minimised: nothing is stored "in case we need it" | | |
| Retention and deletion periods are stated and automated | | |
| Data leaving the region or going to a third party is listed and approved | | |

## Cost

| Check | Answer | Note |
|---|---|---|
| Run cost per month is estimated at today's load and at 3x | | |
| Cost scales with a business metric we can forecast | | |
| There is a budget alert and a named owner | | |
| Build cost (engineer-weeks) is in the doc | | |

## Operability

| Check | Answer | Note |
|---|---|---|
| SLOs are defined and dashboards exist before launch | | |
| Alerts page on symptoms, with a runbook link each | | |
| The on-call team has reviewed the design | | |
| Rollback is tested and takes less than 15 minutes | | |
| Failure of each dependency is described (timeouts, retries, fallbacks) | | |

## Verdict

{{ Approve / Approve with conditions / Changes needed. List each condition with an owner and a date. Blocking comments must name the check they relate to. }}
