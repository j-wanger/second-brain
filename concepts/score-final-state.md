---
name: "Score the final state, not the best turn"
aliases: [no OR across turns]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: grade-by-world-evidence, type: supports, why: "the world's end state is what the user gets"}
---
In a multi-turn run, judge what holds at the end. Crediting a check that passed in any turn rewards work that was right once and later broken.

## Implementations
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench merges checklist scores with an OR across turns (the case to avoid)

## History
- 2026-11-15 b3: created from pi-Bench
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
