---
name: Stale memory scored below chance after a rule change
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
  - {to: memory-fit-for-use, as: evidence+}
---
After a rule change, a memory at 1.00 dropped to 0.00, below chance at .125, and recovered only to 8% (52% with drift-aware curator wording), since its update trigger matched a fact's identity, not its value.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: agentmem attack framework and edit-error notes; synthetic PropWorld, 64 facts, Qwen3.6-27B, single seed, exploratory

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
