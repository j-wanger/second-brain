---
name: Flag memory arms that rendered almost nothing
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Flag in the run summary any memory arm that rendered under 32 tokens or under 5% of the median arm, since it is effectively a second no-memory arm; one such memory was a single stored agent action.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: bench/controller.py; read, not run

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
