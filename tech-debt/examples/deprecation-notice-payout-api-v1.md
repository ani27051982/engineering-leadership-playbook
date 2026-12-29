<!--
Worked example of a deprecation notice: payout API v1, sent to every consumer.
Author: Animesh Kumar Dubey
template: deprecation-notice
Fictional: the company, API and dates are invented for teaching.
-->

# Deprecation: payout API v1

## What is deprecated

Every endpoint under `/v1/payouts`, including `POST /v1/payouts`, `GET /v1/payouts/{id}` and the v1 batch file upload. SDK versions 4.x and earlier call these endpoints.

## Why

v1 cannot tell a retried request from a new one, so a network timeout followed by a retry can send a payout twice. v2 requires an idempotency key on every payout request, so a retry returns the original payout instead of creating another. v2 is also faster (median 90 ms against 160 ms) and supports multi-currency payouts in one call.

## What to use instead

Payout API v2. With the official SDK, upgrade to version 5 and pass a stable reference for each payout:

```text
Before (SDK 4.x):  payouts.create(seller_id, amount, currency)
After  (SDK 5.x):  payouts.create(seller_id, amount, currency, reference=invoice_id)
```

The SDK turns `reference` into an idempotency key and stores it, so retries are safe automatically. For custom HTTP clients, send an `Idempotency-Key` header that stays the same across retries of one payout; the migration guide has examples in four languages.

## Timeline

| Date | What happens |
|---|---|
| 3 February | Announced; new integrations can no longer get v1 credentials |
| 5 May | Every v1 response carries `Deprecation` and `Sunset` headers |
| 20 May, 3 June, 17 June | Brownouts: v1 returns 503 for 15 minutes at 14:00 UTC |
| 1 July | v1 returns 410 Gone, except for consumers with a granted extension |
| 31 July | v1 removed |

## What you need to do

- [ ] Find your v1 usage: the developer dashboard lists v1 calls from your account by endpoint.
- [ ] Upgrade to SDK 5 (most integrations: under 1 day of work) or add idempotency keys to your HTTP client (typically 2 to 3 days).
- [ ] Choose a stable reference for each payout (an invoice or settlement ID that does not change on retry).
- [ ] Test in the sandbox, which already serves v2.
- [ ] Switch production traffic and confirm the dashboard shows zero v1 calls.

## Help

Questions in the developer forum's payouts category, or through your account manager. Weekly office hours on Thursdays at 15:00 UTC from February to June, with the Payouts engineering team. If you cannot finish by 30 June, ask your account manager for an extension before 1 May: the Payouts engineering manager decides, and needs your planned date and the reason. Extensions run to 17 July at the latest, two weeks before v1 is removed.
