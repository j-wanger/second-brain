---
name: Execution signals beat a model judge for spec refinement
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
With the search fixed (GPT-4o), refining specs on self-generated tests scored 93.2, hidden ground-truth tests 94.8, and a model judge in place of execution 73.6; lowering test coverage to 0.3 gave 87.5.

## Sources
- notes/items/arxiv-org-abs-2610-15708.md: signal study; one model on one benchmark

## History
- 2026-11-16 b56: created from SpecForge
