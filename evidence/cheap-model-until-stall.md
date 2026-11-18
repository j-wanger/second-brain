---
name: Let a cheap model refine until the score stalls before calling a strong one
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Before any strong-model call, a cheap model refines the seed until the score stalls.

## Sources
- notes/items/arxiv-org-abs-2610-03675.md: sec. 2.2 cold start; the ablation over two tasks scored lower without it
- sources/repos/chchenhui__frugalevo.md: repo _wants_new_strategy: cheap calls first, an improving plan is reused, and a new guide strategy is bought only after strategy_patience barren rounds

## History
- 2026-11-16 b18: created from FrugalEvo
- 2026-11-17 b118: Sources line from the FrugalEvo repo; statement unchanged
