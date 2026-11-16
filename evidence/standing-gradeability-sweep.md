---
name: Re-check every item's tests on base and gold as a standing check
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
As a standing check, run every item's tests on the base state, where they must fail, and on each correct implementation, where they must pass, through the grader's own runner, one sandbox per item.

## Sources
- notes/items/arxiv-org-abs-2601-13295.md: CooperBench scripts/check_gradeable.py, and check_combined.py with sibling features' gold applied

## History
- 2026-11-16 b13: created from CooperBench
