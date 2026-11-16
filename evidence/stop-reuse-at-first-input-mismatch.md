---
name: On resume, stop reusing cached results at the first input mismatch
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Key each cached step result by its position plus a hash of its inputs, and on resume stop reusing at the first mismatch, so a changed upstream result never feeds a cached downstream one.

## Sources
- notes/items/gh-tintinweb-pi-subagents.md: pi-subagents' workflow journal; read, not run

## History
- 2026-11-16 b15: created from tintinweb/pi-subagents
