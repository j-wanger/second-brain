---
name: One retry with the failing test and its error fixed some tests
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
One retry that included the failing generated test and its error message fixed 15.6% of failing tests.

## Sources
- notes/items/arxiv-org-abs-2302-06527.md: RetryWithError refiner, RQ5
- notes/items/gh-githubnext-testpilot.md: repo study; RetryWithError fires only on a failed test and only once

## History
- 2026-11-16 b54: created from TestPilot
- 2026-11-16 b57: Sources line from the TestPilot repo study
