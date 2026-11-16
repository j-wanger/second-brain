---
name: Count net gain, with regressions, not apparent gain
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Score each item resolved or not both with and without the change and count flips in both directions. Items the change broke offset the ones it fixed.

## Sources
- notes/items/arxiv-org-abs-2511-16858.md: refinement's apparent gain of 8 was a net gain of +5, since 2 resolved instances became unresolved

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study
