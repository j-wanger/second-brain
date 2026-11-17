---
name: Write-time curation resisted a flood that sank an append-everything memory
kind: finding
attached_to:
  - {to: gate-writes-by-expected-lifespan, as: evidence+}
---
An append-everything memory retrieved at k=1 degraded with use from .55 to .25; under a 50% flood of irrelevant experience it fell to .169, while a memory rejecting unrelated content at write time held .863.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: agentmem attack framework; synthetic PropWorld, Qwen3.6-27B, single seed, exploratory

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
