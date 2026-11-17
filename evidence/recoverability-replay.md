---
name: Replay the reference solution at each step of a failed run
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Rebuild each failed run's container and run the reference solution from each step, to test whether the task was still solvable there rather than assuming a labelled step was unrecoverable.

## Sources
- notes/items/arxiv-org-abs-2607-09510.md: Failure as a Process, replay over 434 failed runs

## History
- 2026-11-16 b51: created from Failure as a Process
