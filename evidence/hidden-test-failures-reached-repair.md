---
name: Hidden grading-test failures reached a repair agent's feedback
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
In shipped code, private-test failures with hidden inputs and expected outputs went to the repair agent: 169 stages failed only on private tests, and 39 MBPP problems were fed such a failure (HumanEval: 14 stages, 4 problems).

## Sources
- notes/items/arxiv-org-abs-2402-13521.md: read in the code and output by the note

## History
- 2026-11-16 b49: created from TGen
