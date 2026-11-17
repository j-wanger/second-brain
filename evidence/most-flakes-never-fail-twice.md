---
name: Most flaky tests never failed twice in a row
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
In public rerun data, 63 of 107 flaky tests (58.9%) never failed twice in a row, and a red suite run was followed by green at median 100%, mean 87.4% per module; three of 25 modules sat at 0-25%.

## Sources
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: the note author's recomputation; the outlier modules had a port leak, order dependence or one framework module; same-VM back-to-back runs inflate streaks

## History
- 2026-11-16 b43: created from Lam et al., flaky-test reruns (ISSRE 2020)
