---
name: Check that total tokens are at least turns times first-turn input
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before comparing token counts across runtimes, record each row's token source and check the invariant that total tokens are at least turns times first-turn input; a row below it is not a cumulative count.

## Sources
- notes/items/arxiv-org-abs-2607-22585.md: the note's proposal; one invariant would have caught the paper's mixed accounting (unmeasured)

## History
- 2026-11-17 b71: created from the scaffold-effect paper
