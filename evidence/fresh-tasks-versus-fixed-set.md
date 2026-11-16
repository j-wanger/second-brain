---
name: Training on fresh tasks beat a fixed set on one game, not another
status: dropped
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Training a self-improver on random fresh tasks beat training on a fixed set on one game (1.433 vs 0.772), but the result reversed slightly on another.

## Sources
- notes/items/arxiv-org-abs-2611-02797.md: Table 4; one game each, no variance

## History
- 2026-11-16 b19: created from SelfImprove-Bench
- 2026-11-16 f-b19: dropped (verifier b19, log 2332: it concerns how training tasks are sampled, not whether held-out data matches a claim, and it reversed on the second game with no variance); no idea in the store covers training schedules
