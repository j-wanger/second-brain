---
name: Score a cut by the later failed builds it would miss
aliases: [FBDL]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Classify each later failed build as hit, missed (only removed tests failed) or new-only; compute the missed share under failure-to-fault mappings from optimistic (one fault per build) to pessimistic (one per failure), and report the range.

## Sources
- notes/items/doi-org-10-1145-3213846-3213875.md: sections 3.1 to 3.3; needs enough failed builds (the paper required over 20 per project); tune a cut on older failures and judge it on newer ones

## History
- 2026-11-16 b11: created from the test-suite reduction study
