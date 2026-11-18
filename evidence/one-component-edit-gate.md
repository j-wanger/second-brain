---
name: Reject a harness edit outside the one diagnosed component
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
A deterministic gate rejects a harness edit that touches any path outside the one diagnosed component, removes anchored regions, exceeds the always-loaded byte cap, or adds more than four hooks.

## Sources
- notes/items/gh-icyaaaww-dsh-soul.md: src/gate.js checkStructure; all validation uses deterministic model stand-ins, no real-model results

## History
- 2026-11-16 b21: created from dsh-soul
- 2026-11-17 b132: Sources line added from the dsh-soul repository note
- 2026-11-18 f-b132: icyaaaww__dsh-soul line removed (verifier b132, log 18234): the same file of the same repository is now cited twice as two sources for one technique
