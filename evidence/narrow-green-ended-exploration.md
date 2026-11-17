---
name: Agents stopped exploring once a narrow selected test set passed
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Given a narrow selected set of regression tests, two coding agents lost 8 and 17 issues they had solved before: their selected tests all passed, so they stopped exploring.

## Sources
- notes/items/arxiv-org-abs-2510-18270.md: TestPrune section 5.3.2

## History
- 2026-11-16 b50: created from TestPrune
