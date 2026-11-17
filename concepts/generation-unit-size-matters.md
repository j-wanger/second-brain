---
name: The unit an agent generates per call changes the result
aliases: [generation granularity, whole module vs per function]
kind: tradeoff
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations: []
---
How much an agent generates in one call is a design choice that moves the result: filling a whole module in one call can beat filling it one function at a time.

## Implementations
- notes/items/gh-commit-0-commit0.md: the baseline agent makes one aider call per target file; per-function filling was the ablated alternative
- notes/items/arxiv-org-abs-2502-05368.md: Otter has the model write whole test functions, not diffs, because training data holds more whole functions (unmeasured)

## History
- 2026-11-16 f-b14: created from evidence/whole-module-beat-per-function (b14, Commit0), which verifier b14 judged an item no idea covered (b14 store_gap), wrongly attached to small-shards-localize-failures
- 2026-11-16 b55: refined, Implementations line from Otter
