---
name: Route a failing generated test to a repair prompt for its failure type
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Split failing generated tests into compile errors and assertion failures, and give each type its own fix prompt.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen unit_test_gen.py; six named fix strategies

## History
- 2026-11-16 b50: created from MutGen
