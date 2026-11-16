---
name: Multiply coverage by fail-before and pass-after
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Score each generated test contribution as coverage of the changed lines times fail-before times pass-after, so a test that never separates old from fixed code scores zero whatever its coverage.

## Sources
- notes/items/arxiv-org-abs-2412-02883.md: TDD-Bench Verified run_evaluation.py; an ERROR on old code also counts as fail-before

## History
- 2026-11-16 b25: created from TDD-Bench Verified
