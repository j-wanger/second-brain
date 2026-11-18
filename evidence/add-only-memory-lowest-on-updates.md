---
name: Add-only memory scored lowest on knowledge updates
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
---
On LongMemEval, a memory that adds new facts beside old ones and never overwrites scored 93.6 on knowledge update against 98.6 and 98.2 on single-session recall; the vendor attributes the gap to older similar facts still surfacing.

## Sources
- sources/repos/mem0ai__mem0.md: memory-evaluation docs; vendor-run on its managed platform, about 1 point of judge noise; categories also differ in difficulty

## History
- 2026-11-18 b140: created from the Mem0 repo study
