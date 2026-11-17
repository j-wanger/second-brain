---
name: Combine search variants by their behaviour, not their text
aliases: [GEPA merge, crossover of prompt variants, complementarity]
kind: pattern
parent: search-from-an-archive
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: select-changes-with-the-deployed-agent, type: supports, why: "the same merge step helped one model and hurt another"}
---
Applied to combining two variants: wait for a plateau and choose pairs by behaviour, such as examples where exactly one is right, not by prompt text. Merge gains were small and near seed noise beside reflection's.

## Implementations
- notes/items/arxiv-org-abs-2610-34027.md: a behavioural probe waits for a plateau, skips weak or lopsided parents and ranks pairs by complementarity, the share of examples where exactly one parent is correct

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic, as a child of search-from-an-archive (adds how and when to combine two parents)
