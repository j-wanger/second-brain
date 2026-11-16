---
name: Full coverage did not separate good generated tests from bad
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Fail-to-pass generated tests reached 0.91-0.95 coverage of the changed lines, but about 35% of one model's non-flipping tests also had full coverage, so coverage alone did not show correctness.

## Sources
- notes/items/arxiv-org-abs-2412-02883.md: TDD-Bench Verified adequacy analysis, GPT-4o

## History
- 2026-11-16 b25: created from TDD-Bench Verified
