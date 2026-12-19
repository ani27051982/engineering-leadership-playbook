<!--
Worked example of an incident status update: the second update for INC-3104.
Author: Animesh Kumar Dubey
template: status-update
Fictional: the company, people, systems and numbers are invented for teaching.
-->

# INC-3104 update 2: SEV2, Identified

## Headline

Since 09:04 UTC, about 4 in 10 requests to the payouts API in our EU region are failing, and scheduled payouts to sellers are running late. No payouts have been lost.

## Impact

| Field | Value |
|---|---|
| Who is affected | Marketplaces using the EU region; other regions are not affected |
| What they see | Payout API calls time out or return errors; scheduled payouts are delayed |
| Started | 09:04 UTC |
| Data at risk | None lost or duplicated; about 30,000 payouts delayed so far |

## Current status

We have identified the cause: a configuration change at 09:02 UTC made background payout jobs use all of the database connections that the API also needs. We are rolling that change back now and pausing the background jobs so that API requests succeed again. We expect errors to stop within 20 minutes of the rollback.

## Next steps

- Roll back the configuration change: L. Haddad, expected by 10:20 UTC.
- Pause background payout jobs until the API is healthy: F. Adeyemi, expected by 10:25 UTC.
- Restart the jobs at the old setting and send the delayed payouts: L. Haddad, after the API is healthy.

## Next update

10:45 UTC, or sooner if the status changes.
