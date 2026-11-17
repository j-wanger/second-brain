---
name: Distill experience in a separate call that sees only training data
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Distill cross-campaign experience in a separate read-only sandboxed agent call fed only training-side decisions and paired changes, and told never to read final results, test folders or held-out trajectories.

## Sources
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: loops/learning.py; the test bar is an instruction, since a read-only sandbox does not stop reading (unmeasured)

## History
- 2026-11-17 b95: created from the dsh-harness-evolution repo study
