---
name: Merging duplicates amplified label noise
kind: finding
attached_to:
  - {to: append-only-memory, as: evidence+}
---
Merging duplicate records into one assertion amplified label noise to about 1.4 times the input error rate, while redundant append stayed near 1.0; a whole-rewrite cheatsheet invented a false theory and fell from .55 to .22.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: agentmem noise-robustness notes; synthetic PropWorld, Qwen3.6-27B, single seed; the rewrite run reached only u24 of 192

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
