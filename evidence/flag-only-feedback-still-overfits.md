---
name: Hiding the test behind a pass/fail flag did not stop overfitting
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Showing the refiner only a pass/fail flag instead of the test left overfitting at 57-72% of refined passes, and resolves dropped a little.

## Sources
- notes/items/arxiv-org-abs-2511-16858.md: Table 2; 14-22 instances per cell, so the rates are noisy (note's inference)

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study
