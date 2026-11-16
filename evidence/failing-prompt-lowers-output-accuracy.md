---
name: Asking for a failing test lowered expected-output accuracy
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Qwen2.5 7B on the hardest split: random tests reached 26% attack and 57% output accuracy; tests prompted to fail reached 40% attack but only 41% output accuracy. Raising one side of a checker can lower the other.

## Sources
- notes/items/arxiv-org-abs-2502-01619.md: UTGen Table 1; one 7B model, single-function Python benchmarks

## History
- 2026-11-16 b13: created from UTGen/UTDebug
