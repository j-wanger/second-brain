---
name: "Tests failing by assertion were usually real; erroring tests rarely"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Generated tests that failed on the old code by assertion were fail-to-pass 57% of the time; tests that errored were fail-to-pass only 3.7% of the time.

## Sources
- notes/items/arxiv-org-abs-2502-05368.md: Table 2

## History
- 2026-11-16 b55: created, from the Otter paper note
