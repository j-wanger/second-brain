---
name: Given a correct graph, an agent read too few hops
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
  - {to: precompute-before-the-question, as: evidence-}
---
On four hard dependency questions an agent given a correct dependency graph regressed: it read only one or two hops where a full transitive closure was needed. Without the graph it had searched more thoroughly and answered correctly.

## Sources
- notes/items/arxiv-org-abs-2601-10112.md: RIG; all four regressions from one agent (Cursor) on medium or hard questions

## History
- 2026-11-17 b74: created from RIG (2601.10112)
