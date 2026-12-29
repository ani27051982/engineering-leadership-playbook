<!--
Worked example of a design doc: adding an internal LLM gateway at Northwind Ledger.
Author: Animesh Kumar Dubey
template: design-doc
Fictional: the company, people, numbers and vendors are invented for teaching.
-->

# Design doc: one gateway for every call to a language model

| Field | Value |
|---|---|
| Author(s) | Platform team (tech lead: A. Varga) |
| Reviewers | Security (M. Lindqvist), Privacy (D. Achterberg), Finance (J. Mensah), SRE (T. Brandt), Support tools (K. Duarte) |
| Status | Approved, with conditions from the review |
| Decision needed by | 30 April; two more teams plan to launch model features in Q3 |
| Related | ADR-0012 (all model traffic goes through the gateway), design review checklist for this doc |

## Summary

Five teams call two external model providers directly, with their own keys, no shared limits and no record of what data leaves the company. Spend has grown from 4,000 to 31,000 a month in six months with no owner, and a support transcript containing a customer's bank details was sent to a provider in February. We propose a small internal gateway that every model call goes through: it authenticates the calling service, redacts personal data, enforces per-team budgets, routes and falls back between providers, and logs usage. The trade-off is one more hop (about 15 ms) and one more critical service for the Platform team to run. Build cost is about 14 engineer-weeks; run cost is about 1,200 a month, against expected savings of 6,000 to 9,000 a month from caching and routing.

## Context

| Team | Use | Calls per day | Monthly spend | Contains personal data? |
|---|---|---|---|---|
| Support tools | Reply suggestions for agents | 48,000 | 14,500 | Yes: customer messages |
| Invoicing | Extracting fields from uploaded invoices | 22,000 | 9,800 | Yes: names, addresses, bank details |
| Risk | Summarising case notes | 3,500 | 3,100 | Yes |
| Developer tools | Code review comments in CI | 9,000 | 2,900 | No (source code only) |
| Data | Classifying merchant categories | batch, 1.2 M a month | 700 | No |

Problems:

1. **Data leaves without control.** Only Invoicing has a data processing agreement reviewed by Legal. No team redacts. Prompts are logged in three different places with different retention.
2. **Cost has no owner.** Finance sees one invoice per provider. Nobody can say which feature costs what, and one runaway retry loop in Risk cost 2,300 in a weekend in March.
3. **No resilience.** When Provider A had a 70-minute outage in January, reply suggestions failed for every support agent; Provider B could have served them.
4. **Key sprawl.** Eleven provider keys exist, two of them in CI variables readable by every engineer.

## Goals and non-goals

**Goals:**

- 100% of model calls from production go through the gateway by the end of Q3, measured by egress logs to provider domains.
- Personal data in prompts redacted for every team without a signed data agreement, with a false-negative rate below 1% on the labelled test set of 2,000 support messages.
- Spend attributed per team and per feature daily; hard budget per team, with alerts at 80%.
- Gateway availability of 99.9% over 30 days, and added latency below 25 ms at p99 (excluding the provider's own time).
- Fallback to the second provider within 5 seconds of the first one failing, for the use cases that allow it.

**Non-goals:**

- Hosting our own models. We may later; the gateway's provider interface will allow it.
- Prompt management, evaluation suites or agent frameworks. Teams keep those; the gateway records what they need.
- Blocking teams from choosing a model. The gateway enforces policy, not taste.

## Options considered

| Criterion | A: build a thin gateway | B: adopt an open-source model proxy | C: shared client library | D: do nothing |
|---|---|---|---|---|
| Central control of keys and egress | Yes | Yes | No: keys still in each service | No |
| Redaction we can audit | Yes, our code | Partly: plugin we would maintain | Yes, but per service version | No |
| Budget enforcement | Yes | Yes | Weak: each process counts alone | No |
| Effort | 14 engineer-weeks | 8 engineer-weeks, plus upgrades | 6 engineer-weeks, plus every team upgrading | 0 |
| Run cost per month | about 1,200 | about 1,200 | 0 | 0 |
| New critical service | Yes | Yes | No | No |

### Option A: build a thin gateway

```mermaid
flowchart LR
    S1[support-assistant] --> a
    S2[invoice-extractor] --> a
    S3[risk-notes] --> a
    S4[CI code review] --> a
    S5[merchant classifier] --> a
    subgraph G[llm-gateway]
        a[authenticate service] --> b[check team budget]
        b --> c[redact personal data]
        c --> d[route and fall back]
    end
    d --> P1[Provider A]
    d -->|fallback| P2[Provider B]
    d -->|cacheable use cases| C[(response cache)]
    d --> L[(usage ledger)]
    subgraph KEY[Color key]
        direction TB
        k1[Calling services] ~~~ k2[Gateway steps]
        k2 ~~~ k3[Gateway data stores] ~~~ k4[External providers]
    end
    classDef caller fill:#dbeafe,stroke:#1d4ed8,color:#111827
    classDef step fill:#dcfce7,stroke:#15803d,color:#111827
    classDef store fill:#ede9fe,stroke:#6d28d9,color:#111827
    classDef ext fill:#fee2e2,stroke:#b91c1c,color:#111827
    class S1,S2,S3,S4,S5,k1 caller
    class a,b,c,d,k2 step
    class L,C,k3 store
    class P1,P2,k4 ext
```

A stateless service in Go behind the internal load balancer. Services call it with their workload identity; there are no provider keys outside the gateway. Each request names a `use_case` registered in a config file that states the allowed models, whether fallback is allowed, the redaction policy and the budget. Responses to identical prompts on cacheable use cases (merchant classification, invoice extraction of the same file) are cached for 24 hours. The gateway returns model output as untrusted text: each caller validates it like user input before it reaches a query, a shell or another prompt.

Rate limiting and budgets follow the token-bucket approach in [rate limiting](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/rate-limiting); provider failover uses a [circuit breaker](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/circuit-breaker) per provider and [retry with backoff](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/retry-backoff) with a retry budget, so a provider outage does not turn into a retry storm.

### Option B: adopt an open-source model proxy

Faster to start, and it covers routing and budgets. Redaction would be a plugin we write and maintain against someone else's release cycle, and the security review flagged that the project's admin UI would need to be disabled and fenced off. We would own the risk without owning the code.

### Option C: shared client library

No new service, but keys stay in every service, egress cannot be enforced, and budgets are counted per process. It solves the convenience problem, not the control problem.

## Decision

Option A. Central control of keys and egress was the deciding criterion: it is the only way to make the February data leak impossible rather than unlikely. Option B needs less build effort (8 engineer-weeks against 14), but auditable redaction is the part we most need to own. We accept a new critical service: the gateway is stateless, runs in three zones, and use cases that allow it fall back to calling the provider through an emergency egress path if the gateway is down for more than 10 minutes (an SRE decision, logged).

## Risks

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| Redaction misses personal data | Medium | Data sent to a provider without an agreement | Labelled test set in CI; weekly sampling review by Privacy; block-list of field patterns as a second layer | D. Achterberg |
| Redaction removes text the model needs | Medium | Worse suggestions | Per-use-case policy; measure suggestion acceptance rate before and after | K. Duarte |
| The gateway becomes a bottleneck | Low | All model features down | Stateless, autoscaled, load tested to 5x; emergency egress path | T. Brandt |
| Teams route around the gateway | Medium | Goals missed silently | Egress firewall blocks provider domains except from the gateway, from week 10 (Invoicing from week 12) | A. Varga |
| Caching returns a stale or wrong answer | Low | Wrong extraction | Cache only on use cases that opt in; key includes model version and prompt hash | A. Varga |

## Rollout

1. **Weeks 1 to 6: build** the gateway with authentication, budgets, routing and usage logging. Redaction in log-only mode.
2. **Weeks 7 to 8: Developer tools and Data** move first (no personal data, tolerant of latency).
3. **Weeks 9 to 10: Support tools and Risk** move, with redaction enforcing. Exit criterion: acceptance rate of reply suggestions within 2 points of the baseline.
4. **Week 10: egress firewall** blocks direct provider access from every other workload except Invoicing's, which has not moved yet. The keys of the teams that moved are revoked the same day.
5. **Weeks 11 to 12: Invoicing** moves last, because its extraction quality is the most sensitive to redaction; it keeps a reviewed exemption for bank fields it must read. Its firewall exception closes and its key is revoked at the end of week 12.

Rollback for any team is a config change back to direct calls until its direct access closes (week 10, or week 12 for Invoicing); after that it needs an SRE-approved firewall exception.

## Cost

| Item | Estimate |
|---|---|
| Build | 14 engineer-weeks (2 engineers for 7 weeks) |
| Run | about 1,200 a month today, about 2,400 at 3x the calls (compute, usage ledger storage, logs) |
| Expected savings | 6,000 to 9,000 a month: about 3,000 from a 30% cache hit rate on Data and Invoicing, the rest from routing Developer tools and the simpler Support tools prompts to a cheaper model |
| On-call | Platform team adds the gateway to its rotation; expect fewer than 2 pages a month |
| Cost of not doing it | Unbounded spend, and a repeat of the February incident with each new feature |

## Open questions

- Do prompts and responses get stored at all, and for how long? Proposed: metadata for 13 months, redacted content for 30 days. Privacy to confirm by 17 April.
- Who approves a new use case: Platform alone, or Platform plus Security? To be decided at the architecture review.
