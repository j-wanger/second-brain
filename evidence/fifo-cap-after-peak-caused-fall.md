---
name: A late FIFO cap turned steady learning into rise-then-fall
kind: finding
attached_to:
  - {to: evaluate-memory-over-time, as: evidence+}
---
A retrieval memory never rose then fell across 28+ configurations until a FIFO record cap switched on at update 30, which dropped it from .458 to .385 (K=8) while the unbounded control kept rising.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: agentmem final mechanism notes; synthetic PropWorld, ground-truth-fed, Qwen3.6-27B, one train seed, eval noise about .03; internal working notes

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
