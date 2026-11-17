---
name: A report's retried count is not a flake count
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Read in code, a test reporter's retried output counted tests that failed every attempt and left out one runner's recorded flaky failures, so it is not a count of tests that failed then passed.

## Sources
- notes/items/gh-mikepenz-action-junit-report.md: action-junit-report's parser; inferred from code, not run

## History
- 2026-11-16 b46: created from action-junit-report
