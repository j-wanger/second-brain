---
name: Consider a task's risk factors when dividing and reviewing it
aliases: [difficulty budget]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: small-diffs-for-review, type: supports, why: "both limit how much one change carries so its defects stay findable; this one counts risk factors such as handoffs and agent-written code, not diff size"}
---
Consider the risk factors a task carries, such as agent-written code, handoffs and hard features, as a prompt to divide it or review it more closely. Keep one party responsible for the whole outcome.

## Implementations
- sources/repos/BoundaryML__baml.md: a post-mortem of an agent-written runtime bug names a difficulty budget, asks for review rounds and one owner for risky work, and scores tests by coverage of the dimension matrix (unmeasured)

## History
- 2026-11-17 b90: created from the BAML repo; no idea covered limiting compound risk within one task
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/8 (sources/owner/2026-11-26-walkthrough-verification-8-dividing-and-routing-work.md); reviewer-accepted wording (review/verification-8-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
