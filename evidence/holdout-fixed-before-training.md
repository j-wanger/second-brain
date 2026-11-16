---
name: Generate holdout tasks first and keep candidates off them
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Generate holdout tasks first so they are fixed before training, fingerprint task descriptors to reject duplicates, load the committed agent read-only for holdout, and validate candidates only on training tasks.

## Sources
- notes/items/arxiv-org-abs-2611-02797.md: benchmark/tasks.py, runner.py; different descriptors can still produce the same game state

## History
- 2026-11-16 b19: created from SelfImprove-Bench
