---
name: Call a test non-flaky only after reruns sized to the flake rate
kind: technique
attached_to:
  - {to: zero-count-bounds-the-rate, as: technique}
---
Call a test non-flaky only after enough consistent reruns, with n set from 1-(1-p)^n: 500 reruns catch a 1% flake 99.3% of the time.

## Sources
- notes/items/arxiv-org-abs-2607-09345.md: C-IDoFT's labelling rule (RQ2)

## History
- 2026-11-16 b33: created from How Far Are We from Detecting Flaky Tests?
