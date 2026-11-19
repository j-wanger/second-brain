---
name: An action's cost level, set outside the agent, decides its controls
aliases: [cost-of-error policy, cost levels A/B/C, risk tiers for agent actions]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: budget-risk-factors-per-task, type: overlaps, why: "shared: risk is graded before work runs and decides how it is handled; differs: that caps the risk factors one task combines, this maps the cost level of one action to its controls"}
  - {to: block-only-high-risk-actions, type: borrows_from, why: "keeping level A small: only high-risk actions block or wait for a person"}
  - {to: fixed-boundary-over-approvals, type: borrows_from, why: "keeping level A small: approvers stop reading, so most actions run inside a fixed boundary"}
  - {to: guard-the-boundary-out-of-reach, type: borrows_from, why: "level A: the guard before an irreversible action sits out of the agent's reach"}
  - {to: consent-names-the-dangerous-step, type: borrows_from, why: "level A: the person consents to the named step, not to the outcome it serves"}
  - {to: remeasure-checker-on-change, type: borrows_from, why: "level B: the independent checker is re-measured whenever what it was measured on changes"}
  - {to: review-only-the-anomalies, type: borrows_from, why: "human attention goes to anomalies, not routine changes"}
  - {to: review-checks-correctness-not-need, type: borrows_from, why: "human attention goes to the premise at plan time, which review of the work does not check"}
  - {to: no-silent-failure, type: borrows_from, why: "silence is not a level: every level must signal its failures"}
---
Control an agent action by its cost level, set by a rule outside the agent: irreversible actions need consent naming the step and an out-of-reach guard; compounding ones an independent, re-measured check; reversible ones a default and a measured outcome.

## Implementations
- sources/owner/2026-11-19-cost-of-error-policy.md: owner decision setting the A/B/C levels, level A kept small and assigned by a rule outside the agent, and trial priority as cost level times uncertainty
- notes/items/gh-mictx-spec-harness.md: a guard is admitted only when the harm is irreversible, no later gate catches it and its cost is below the expected loss, with one check point just before the irreversible step (unmeasured)

## Notes
- Level A, irreversible (publish, merge, delete, send, change permissions): the agent proposes, a person consents to the named step, behind a guard out of the agent's reach, held by a permission.
- Level B, compounding (memory writes, checker changes, verdicts): the agent acts; an independent checker, re-measured on change, in code.
- Level C, loud and reversible (tool count, wording, retrieval depth): the agent acts on a default; outcomes measured.
- Named levels, never a weighted score.
- Keep level A small, since approvers stop reading: block only high-risk actions; hold the rest in a fixed boundary.
- Trial priority is cost level times uncertainty: a contested level B default gets a trial before adoption.
- Human attention goes to the premise at plan time, level A actions and anomalies.
- Silence is no level: no-silent-failure holds at all levels.

## History
- 2026-11-19 b173: created from the owner's cost-of-error decision record
