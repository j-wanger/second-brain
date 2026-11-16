---
name: Three re-runs mislabelled real flakes as real failures
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Of 82 false positives of a flaky-failure matcher, 24 were real flakes that three re-runs had labelled real; most others had generic messages such as a test timeout.

## Sources
- notes/items/arxiv-org-abs-2310-06298.md: Section 5.4

## History
- 2026-11-16 b41: created from the SAP HANA flaky-symptom matching paper
