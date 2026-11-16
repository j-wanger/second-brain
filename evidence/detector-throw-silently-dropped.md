---
name: A scanner silently dropped any detector that threw
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Read in code, a scanner used as an agent gate runs its 22 detectors with Promise.allSettled and silently drops any that throws; every hook error handler returns success, so a broken hook is silent too.

## Sources
- notes/items/gh-scanaislop-aislop.md: src/engines/ai-slop/index.ts and the hook catches; read, not run

## History
- 2026-11-16 b38: created from aislop
