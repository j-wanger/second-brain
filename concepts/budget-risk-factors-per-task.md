---
name: Cap how many risk factors one task combines
aliases: [difficulty budget]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: small-diffs-for-review, type: supports, why: "both limit how much one change carries so its defects stay findable; this one counts risk factors such as handoffs and agent-written code, not diff size"}
---
Count the risk factors a task carries, such as agent-written code, handoffs and hard features, and cap how many one task combines. Give risky work a single end-to-end owner.

## Implementations
- sources/repos/BoundaryML__baml.md: a post-mortem of an agent-written runtime bug names a difficulty budget, asks for review rounds and one owner for risky work, and scores tests by coverage of the dimension matrix (unmeasured)

## History
- 2026-11-17 b90: created from the BAML repo; no idea covered limiting compound risk within one task
