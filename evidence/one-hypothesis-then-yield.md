---
name: The mutator makes one hypothesised change, smoke-checks it and yields
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
The mutation prompt asks for one hypothesis, one coherent change and one bounded smoke check, then a yield call with summary, approach label and files changed; the first yield ends the session, and the label feeds the lineage.

## Sources
- notes/items/gh-twaldin-hone.md: hone optimizer/assets/prompts.ts; read, not run

## History
- 2026-11-16 b24: created from hone
