---
# Incident status update template: one update per post, on a fixed cadence.
# Author: Animesh Kumar Dubey
# The comms lead fills this in. Delete this front matter in a saved copy and
# put "template: status-update" in the header comment instead.
required_sections:
  - Headline
  - Impact
  - Current status
  - Next steps
  - Next update
---

# {{ INC-NNNN }} update {{ N }}: {{ SEV level }}, {{ Investigating / Identified / Mitigated / Resolved }}

## Headline

{{ One sentence a customer-facing colleague can repeat: what is broken, for whom, since when. No internal service names. }}

## Impact

| Field | Value |
|---|---|
| Who is affected | {{ customers, regions, share of traffic }} |
| What they see | {{ errors, delays, wrong data }} |
| Started | {{ HH:MM UTC }} |
| Data at risk | {{ none / delayed / possibly incorrect, with counts }} |

## Current status

{{ What we know, what we have tried, what is working. Facts only; say "we do not know yet" when that is true. }}

## Next steps

- {{ action, owner, expected by HH:MM UTC }}

## Next update

{{ HH:MM UTC, or "when the status changes, at the latest HH:MM UTC". SEV1: every 30 minutes. SEV2: every 60 minutes. }}
