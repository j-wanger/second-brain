---
name: A few reruns miss flaky tests
kind: finding
attached_to:
  - {to: zero-count-bounds-the-rate, as: evidence+}
---
88% of flaky tests passed within five consecutive reruns, so a single rerun misses some; another study kept finding new flaky tests after 10,000 runs.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 5.1.2, citing Lam et al. and one other study

## History
- 2026-11-16 b35: created from the flaky-test survey
