---
name: Half the tests with a unique kill added no coverage
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
About half of the generated tests that uniquely killed a mutant added no line coverage, so coverage-based admission would have discarded them.

## Sources
- notes/items/arxiv-org-abs-2501-12862.md: ACH Section 6

## History
- 2026-11-16 b25: created from ACH
