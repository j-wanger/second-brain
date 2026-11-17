---
name: A repair loop's reported gain was inflated by leaked hidden tests
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
A loop feeding failing-test advice back raised one model to 87.7% MBPP and 93.3% HumanEval from 82.5% and 87.8%, but hidden grading-test failures reached its feedback, inflating the gain by an unknown amount.

## Sources
- notes/items/arxiv-org-abs-2402-13521.md: leak found by the note in the shipped code, contrary to the paper's statement

## History
- 2026-11-16 b49: created from TGen
