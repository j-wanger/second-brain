---
name: At one large product most test failures were flaky, and three reruns cost a tenth of test time
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
At SAP HANA, 87% of test failures were flaky, and re-running each failed suite three times cost 10% of test time on average.

## Sources
- notes/items/arxiv-org-abs-2310-06298.md: industry paper; SAP spent 78 machine-hours a day on re-runs (the note's figure)

## History
- 2026-11-16 b41: created from the SAP HANA flaky-symptom matching paper
