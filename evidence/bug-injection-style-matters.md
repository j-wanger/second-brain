---
name: Asking a model to inject a bug gave trivial one-line bugs
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence-}
---
Naive "inject a bug" prompting collapsed to one-line edits and trained worst; removing hunks and then restoring runnability was better; mixing in git-history reversion was best.

## Sources
- notes/items/arxiv-org-abs-2512-18552.md: Self-Play SWE-RL ablations

## History
- 2026-11-16 b26: created from Self-Play SWE-RL
