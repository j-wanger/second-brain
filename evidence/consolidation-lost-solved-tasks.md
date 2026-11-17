---
name: Consolidating memory on already-solved tasks lost them
kind: finding
attached_to:
  - {to: append-only-memory, as: evidence+}
---
On ARC tasks a model already solved with no memory, ten epochs of memory consolidation on them cut accuracy from 0.705 to 0.558 (19 tasks) and 0.552 to 0.385 (33 tasks).

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: results/arc_stream-self-eval; gpt-5.4, n=10 per cell, self-eval on the training pool; eval caliber moves numbers up to 20 points; ten recompressions spanned 0.474-0.789 at epoch 10

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
