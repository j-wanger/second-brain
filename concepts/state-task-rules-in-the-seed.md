---
name: A prompt optimizer does not invent rules the seed omits
aliases: [rules in the seed, seed brief]
kind: principle
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: split-proposal-from-credit, type: bounds, why: "search over proposals only reaches rules some proposal already states"}
---
A prompt optimizer rarely invents a task rule that the seed prompt does not state. Write such rules into the seed rather than relying on search to find them.

## Implementations
- notes/items/arxiv-org-abs-2406-11695.md: MIPRO's lessons state that optimizers cannot infer task rules absent from the seed (unmeasured)

## History
- 2026-11-16 b55: created from the MIPRO paper note; no idea covered what prompt search cannot find
