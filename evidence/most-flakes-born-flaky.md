---
name: Most flaky tests were flaky from the commit that added them
kind: finding
attached_to:
  - {to: check-new-tests-for-flakiness, as: evidence+}
---
75% of flaky tests were flaky from the commit that added them.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 5.1.9

## History
- 2026-11-16 b35: created from the flaky-test survey
