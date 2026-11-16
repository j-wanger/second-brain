---
name: Removing the guards on model-written tests cost debugging accuracy
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Qwen2.5 7B, MBPP+Fix, 3 rounds: removing output voting cost 11.4 points with trained tests and 4.0 with random tests; removing backtracking cost 3.2 and 2.2. Without validation, models overfit to the feedback test.

## Sources
- notes/items/arxiv-org-abs-2502-01619.md: UTGen Appendix E Table 8; small single-function problems

## History
- 2026-11-16 b13: created from UTGen/UTDebug
