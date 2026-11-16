---
name: An early-stopping metric credited a critic worse than random
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Early stopping reported +17.7 at 1.35 attempts, but gave +12.9 even to the critic that loses to random at Best@8, so most of the metric's gain does not measure the critic.

## Sources
- notes/items/arxiv-org-abs-2603-03800.md: the note's inference from the paper's own tables

## History
- 2026-11-16 b13: created from the rubric-supervised critic paper
