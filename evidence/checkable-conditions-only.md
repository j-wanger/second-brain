---
name: A model may propose checks, but only ones code can evaluate
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Let a model propose per-task conditions, ground each to a checkable event pattern, and drop any that cannot be grounded; satisfaction is then a fixed rule over tool events with no model call.

## Sources
- notes/items/arxiv-org-abs-2607-28815.md: ECLoop Section 3.1, grounding through an AST index, call graph and class hierarchy; no ablation compares it with a fixed condition list

## History
- 2026-11-16 b13: created from ECLoop
