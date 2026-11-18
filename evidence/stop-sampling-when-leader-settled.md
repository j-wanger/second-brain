---
name: Stop self-consistency sampling once the leading answer is settled
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Instead of a fixed number of self-consistency samples, after each new sample stop once the posterior probability that the leading answer stays ahead reaches a threshold (default 0.95), so easy questions use few samples.

## Sources
- sources/repos/mohsenhariri__scorio.md: scorio/aggregate/online.py, Adaptive-Consistency; a library method, no measured result here

## History
- 2026-11-18 b142: created from the scorio repo study
