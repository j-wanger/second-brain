---
name: Temperature 0 did not make model labels repeatable
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
At temperature 0, repeated runs of the same classification prompt disagreed on up to 25% of tests for one model and 12-15% for another.

## Sources
- notes/items/arxiv-org-abs-2602-05465.md: three runs per prompt; rates slightly inflated because runs were merged on test name and 22 names repeat

## History
- 2026-11-16 b12: created from the LLM flaky-test classification study
