---
name: A flake classifier's MCC rose while its missed faults doubled
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Adding run duration and flake rate to a flake classifier raised MCC from 0.25 to 0.42, while the share of real-fault failures it called flaky rose from 20.3% to 42.3%.

## Sources
- notes/items/arxiv-org-abs-2302-10594.md: RQ2 Table 5 against RQ3; one Chromium tester; rerun outcome is the label

## History
- 2026-11-16 b65: created from the arXiv version of the Chromium flaky-versus-fault study
