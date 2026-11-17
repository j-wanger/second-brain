---
name: A few reruns miss flaky tests
kind: finding
attached_to:
  - {to: zero-count-bounds-the-rate, as: evidence+}
---
88% of flaky tests passed within five consecutive reruns, so a single rerun misses some; another study kept finding new flaky tests after 10,000 runs.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 5.1.2, citing Lam et al. and one other study
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: the primary data: 87.8% never failed more than 5 times in a row and 90.6% never more than 7; seven order-dependent tests failed 100 in a row

## History
- 2026-11-16 b35: created from the flaky-test survey
- 2026-11-16 b43: Sources line from Lam et al. 2020, the study the survey cited; statement unchanged
