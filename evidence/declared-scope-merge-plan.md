---
name: Plan parallel work from declared write scopes and read contracts
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Each work item declares the files it writes and the contracts it reads. Draw a producer-to-consumer edge on overlap, give each file to the first item, order merges topologically and batch disjoint scopes together.

## Sources
- notes/items/arxiv-org-abs-2610-07261.md: NP-Bench planner, 217 lines of pure functions; scopes are hand-written and scope inference is not solved
- sources/repos/sumanyumuku98__Nerveplane.md: src/core/planner.ts, disjoint-scope partition plus Kahn merge order over predicted scopes; cycles broken deterministically and flagged (unmeasured)

## History
- 2026-11-17 b72: created from NP-Bench
- 2026-11-18 b158: Sources line from the Nerveplane repo study; statement unchanged
