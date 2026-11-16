---
name: Most failures left no usable symptom to classify
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence-}
---
At SAP HANA, 70% of test failures came from setup, teardown or timeouts with no usable symptom and were excluded from symptom matching.

## Sources
- notes/items/arxiv-org-abs-2310-06298.md: Section 6.2; the note checked its own CI records and found failed-file entries holding only an exit code

## History
- 2026-11-16 b41: created from the SAP HANA flaky-symptom matching paper
