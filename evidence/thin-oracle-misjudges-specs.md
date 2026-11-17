---
name: "A small correctness test set misjudged generated specs more often"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Correctness false positives for generated postconditions were 1.1% with a large test set and 7% with a small one: a thin oracle for the accept side misjudges the checker.

## Sources
- notes/items/arxiv-org-abs-2310-01831.md: Sec 3.2.1, EvalPlus vs HumanEval tests

## History
- 2026-11-16 b55: created, from the nl2postcond paper note
