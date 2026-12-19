<!--
Guide: getting debt work onto the roadmap and keeping it there.
Author: Animesh Kumar Dubey
-->

# Getting time on the roadmap

Author: Animesh Kumar Dubey

Debt work is rarely refused outright. It is deferred, quarter after quarter, because each roadmap item has a sponsor and a date and the debt has neither. This guide covers the allocation models that work, how to make the case in planning, and how to protect the time once it is agreed.

## Allocation models

| Model | How it works | Works well when | Fails when |
|---|---|---|---|
| Fixed share | 15% to 25% of each team's capacity goes to register items every sprint | Debt is spread across many small items | The top item needs a whole team for six weeks |
| Debt sprint or fix-it week | One sprint a quarter on debt | Teams need a reset and the items are small | It becomes the only time debt is touched |
| Roadmap item | A large debt item is planned like a feature, with a CD3 next to the features | The item is large and its value can be shown | The case is argued without numbers |
| Error-budget policy | When a service exhausts its SLO error budget, the team works on reliability until it recovers | Services have real SLOs | SLOs are aspirational and nobody enforces the policy |
| Boy scout rule | Leave code a little better when you change it | Code debt in active areas | Architecture, dependency or toil debt |

Most teams need two of these at once: a fixed share for the steady stream, and roadmap items for the large ones. Northwind Ledger uses 20% plus roadmap items, with the error-budget policy as a backstop.

```mermaid
flowchart TD
    A[Register item scored] --> B{Fixed date in<br/>next 12 months?}
    B -- yes --> C[Schedule backwards<br/>from the date]
    B -- no --> D{Fits in 2 sprints<br/>of the fixed share?}
    D -- yes --> E[Fixed share,<br/>highest CD3 first]
    D -- no --> F[Split it<br/>guide 03]
    F --> G{First slice fits?}
    G -- yes --> E
    G -- no --> H[Roadmap item<br/>with CD3 next to features]
```

## Making the case in planning

Planning meetings decide in minutes. Bring a one-page case per large item:

| Part | Content | Example: payout API v1 removal |
|---|---|---|
| The problem in business terms | What customers or the company lose | "A retried v1 request can pay a seller twice; we expect about one such incident a year at about 60,000" |
| Interest per week | The cost of delay, with its inputs | 1,724 a week: 570 in engineer time, 1,154 in risk |
| The plan and its first slice | Duration, and what the first slice gives | SDK v5 in 2 weeks moves about 70% of v1 traffic |
| What it displaces | The roadmap item that moves, and its CD3 | Multi-currency statements slip 3 weeks; CD3 about 140 |
| How we will know it worked | The measured outcome | v1 traffic at 0; the 6 hours a week maintaining v1 returned |

Two habits make the case land:

1. **Use the same units as the roadmap.** If features are argued in revenue per week, argue debt in cost per week. If features are argued in customer impact, describe the debt's customer impact.
2. **Show retired items.** "Last quarter we retired two items and recovered 22 hours a week" is the strongest argument for the next allocation.

## Who has to agree

| Person | What they need | How to get it |
|---|---|---|
| Product manager | Confidence that commitments still hold | Show the fixed share in the capacity plan from the start, not as a surprise |
| Engineering manager | A plan that the team can deliver | Owner, duration and first slice for each item |
| Director | Evidence that debt spend pays back | The quarterly roll-up with hours recovered and incidents avoided |
| Finance | Comparable numbers | The same hourly and incident cost figures they agreed to |

Involve the product manager in the monthly register review once a quarter. Product managers who have seen the interest numbers argue for debt work in planning; those who have not see it as engineering's private agenda.

## Protecting the time

Agreed time disappears under pressure unless it is visible and measured.

- **Track it**: the share of each sprint's completed work that was register items, reported monthly. If it is below the agreed share three sprints running, raise it in the next planning meeting with the cost of delay accumulated.
- **Take it back only explicitly**: only a director can move the fixed share to a deadline, in writing, with a date it comes back.
- **Do not hide debt inside feature estimates.** Padding features with debt work erodes trust in estimates and makes the debt invisible, so it is never credited.
- **Finish things.** A half-done migration has the costs of both systems. Prefer one item done over three started.

## Signals that the model is working

| Signal | Healthy trend |
|---|---|
| Hours per week recovered | Rising quarter on quarter |
| Incidents with debt as a contributing factor | Falling |
| Total cost of delay per week on the register | Flat or falling while the system grows |
| Items open more than 2 quarters | Few, and each with a reason |
| Share of capacity actually spent on debt | Close to the agreed share |

## Checklist

- [ ] An allocation model is agreed and written down (fixed share plus roadmap items is a good default).
- [ ] Large items come to planning with a one-page case in roadmap units.
- [ ] The product manager joins the register review quarterly.
- [ ] Debt share of completed work is tracked and reported monthly.
- [ ] Retired items and hours recovered are reported to leadership each quarter.

Next: [migration and deprecation playbooks](05-migrations-and-deprecations.md).
