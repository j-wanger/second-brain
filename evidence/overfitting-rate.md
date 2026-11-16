---
name: Overfitting rate of patches that pass a generated test
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Overfitting rate = patches that pass the generated test but fail gold or regression tests, divided by patches that pass the generated test.

## Sources
- notes/items/arxiv-org-abs-2511-16858.md: Section 4 of the SWE-bench test-overfitting study

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study
