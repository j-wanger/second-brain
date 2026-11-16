---
name: Let a cheap model refine until the score stalls before calling a strong one
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Before any strong-model call, a cheap model refines the seed until the score stalls.

## Sources
- notes/items/arxiv-org-abs-2610-03675.md: sec. 2.2 cold start; the ablation over two tasks scored lower without it

## History
- 2026-11-16 b18: created from FrugalEvo
