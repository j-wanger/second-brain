---
name: A run that graded zero tests is a grading failure
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Classify a trial whose grading counted zero tests as a grading failure, not a result, so it is regraded or rerun instead of scored.

## Sources
- notes/items/arxiv-org-abs-2609-36730.md: outcomes.py classify, _graded_no_tests

## History
- 2026-11-16 b52: created from LibraryDesignBench
