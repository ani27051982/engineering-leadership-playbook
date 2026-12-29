<!--
Worked example of a migration plan: moving every consumer from payout API v1 to v2.
Author: Animesh Kumar Dubey
template: migration-plan
Fictional: the company, customers, systems and figures are invented for teaching.
-->

# Migration plan: payout API v1 to v2

## Summary

Payout API v1 has no idempotency keys, so a retried request can create a second payout; v2 requires them and has been generally available for 14 months. 38 marketplaces and 4 internal services still call v1, about 18% of payout requests. We will move all of them by 30 June and remove v1 on 31 July. Running both costs about 6 engineer-hours a week and carries an estimated 60,000 a year in duplicate-payout risk (register item TD-04).

## Inventory

Usage from the API gateway logs, 30 days to 1 December.

| Consumer | Owner | Usage (calls/day) | Complexity | Migration path |
|---|---|---|---|---|
| 31 marketplaces on the official SDK | Their engineering teams | 210,000 | Low: SDK upgrade and one new parameter | Self-serve |
| 5 marketplaces with custom HTTP clients | Their engineering teams | 64,000 | Medium: add idempotency key generation and storage | Assisted (solutions engineering) |
| 2 marketplaces with batch file integrations through v1 | Their operations teams | 18,000 | High: file format changes | Done by us: a v1-format file adapter that calls v2 |
| Risk case tool | Risk team | 3,100 | Low | Self-serve |
| Support console | Support tools team | 2,400 | Low | Self-serve |
| Reconciliation job | Payouts team | 9,000 | Medium | Done by us |
| Legacy invoice sync | Invoicing team | 1,200 | High: service has no owner on call | Done by us, with Invoicing review |

## Strategy

Migrate consumers onto v2 rather than rebuild v1 behind v2, because v1's contract (no idempotency) is the problem. Make the common case one line: SDK version 5 generates and stores idempotency keys automatically, so 31 of 38 marketplaces upgrade a dependency and pass one new field. We do the hard cases ourselves where the consumer cannot reasonably do them (file integrations, the unowned invoice sync). Progress is driven by deprecation stages with dates, announced with the [deprecation notice](deprecation-notice-payout-api-v1.md); see [guide 05](../05-migrations-and-deprecations.md) for the stage model.

## Phases

| Phase | Entry criteria | Work | Exit criteria | Dates |
|---|---|---|---|---|
| 1. Prepare | Plan approved | SDK v5 released; migration guide; v1 calls tagged by consumer in logs; tracking dashboard | Every consumer identified by name; dashboard live | 6 to 31 January |
| 2. Announce | Phase 1 done | Deprecation notice sent; account managers brief their marketplaces; internal teams get tickets | All 42 consumers acknowledged | 3 February |
| 3. Migrate | Notice sent | Self-serve upgrades; assisted calls for custom clients; we build the file adapter and move the internal jobs | v1 traffic below 2% of payout requests | February to May |
| 4. Warn and brown out | v1 traffic below 5% | Deprecation headers on every v1 response; scheduled 15-minute brownouts on 3 dates, announced 2 weeks ahead | v1 traffic below 0.2%; every remaining consumer has a dated plan | May to June |
| 5. Remove | Phase 4 done; every extension is granted by name and ends by 17 July | v1 routes return 410 Gone from 1 July, except for consumers with an extension; the code is deleted on 31 July | Zero v1 calls for 14 days before the deletion; code, alerts, dashboards and docs for v1 removed | 1 to 31 July |

## Rollback

| Phase | How to go back | Time | Risk |
|---|---|---|---|
| 1 to 3 | Nothing to roll back: v1 still serves all traffic | n/a | None |
| 4 | Cancel the brownout schedule; remove headers | Minutes | None |
| 5 (410 period) | Re-enable v1 routes with a flag | Under 5 minutes | None, the code is still deployed |
| 5 (code deleted) | Revert the deletion commit and redeploy | About 1 hour | Low; done only for a contractual emergency, decided by the Payouts EM and the account owner |

## Tracking

The "Payout API v1" dashboard shows daily v1 calls by consumer, the share of payout traffic on v1, and the list of consumers with no plan. It is reviewed in the weekly Payouts planning meeting and summarised monthly in the engineering review. A consumer with no activity on its migration for 3 weeks is escalated to its account manager (external) or engineering manager (internal).

## Done when

- Zero v1 calls for 14 consecutive days.
- v1 routes, handlers, the v1 SDK path and v1 tests deleted from the repository.
- v1 alerts and dashboards removed; on-call runbooks updated.
- Register item TD-04 retired with the measured outcome (hours per week spent on v1 and duplicate-payout incidents, both expected to reach zero).
