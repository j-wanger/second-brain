---
name: Group flaky tests by the set of runs where each failed
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Represent each flaky test as the set of run IDs where it failed, then group tests by Jaccard distance between those sets, or by exact match, so one shared cause gets one fix.

## Sources
- notes/items/arxiv-org-abs-2504-16777.md: Systemic Flakiness clustering method

## History
- 2026-11-16 b32: created from Systemic Flakiness
