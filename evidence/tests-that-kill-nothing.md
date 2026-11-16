---
name: Flag tests that kill no mutant as redundancy candidates
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Link each mutant to the tests that covered and killed it, mark each test Killing, Covering or NotCovering, and treat tests that kill nothing as candidates for duplicate or useless tests.

## Sources
- notes/items/gh-stryker-mutator-mutation-testing-elements.md: the metrics library's relate step
- notes/items/arxiv-org-abs-2506-03136.md: per-test kill profiles over correct implementations and mutants show dead tests (kill nothing) and duplicates (identical kill sets), inferred use
- notes/items/gh-mizchi-mutator.md: mutator --kill-matrix lists kill-nothing, subsumed and identical-kill-set tests; README calls it secondary, not a selection criterion

## History
- 2026-11-16 b10: created from the mutation-testing-elements schema
- 2026-11-16 b26: Sources line from CURE; statement unchanged
- 2026-11-16 b28: Sources line added, from mutator
