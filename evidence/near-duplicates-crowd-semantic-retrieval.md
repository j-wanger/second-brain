---
name: Near-duplicate records crowded semantic retrieval
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
With native semantic retrieval and no attack, a memory fell from .61 to .11 over 768 updates as 64 facts became 573 near-duplicate records crowding the top-10; with exact lexical keys it stayed at .98.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: agentmem attack framework; synthetic PropWorld, Qwen3.6-27B, all-mpnet embedder, single seed, exploratory

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
