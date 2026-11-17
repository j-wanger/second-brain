---
name: An eval gate exits unmeasurable instead of passing a broken run
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Give the eval gate a third exit, unmeasurable, for a missing, malformed or partial artifact, a gating cell with zero assessable rows, or an evaluator that raised; such errors are never retried and never excluded into a green pass.

## Sources
- sources/repos/Arize-ai__phoenix.md: evals/pxi/README.md and gate.py (unmeasured)

## History
- 2026-11-17 b88: created from the Phoenix repo
