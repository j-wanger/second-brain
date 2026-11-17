---
name: A learned tester's tests as RL reward matched ground-truth labels
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Using unit tests from a separately trained 4B tester as the reinforcement learning reward for a 14B coder gave gains the authors call comparable to ground-truth-labelled supervision, on code accuracy, unit-test accuracy and Best-of-N accuracy.

## Sources
- sources/repos/Gen-Verse__CURE.md: README; one model, numbers only in a figure, no run count or significance test

## History
- 2026-11-17 b94: created from the CURE repo note
