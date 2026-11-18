---
name: A model resolving conflicts writes only the overlapping hunks
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A model resolving sync conflicts gets no tools and only the overlapping hunks, returning one JSON result per unit (replacement text, a whole existing settings unit, or refuse); code assembles all other bytes and fails closed on malformed output.

## Sources
- sources/repos/narumiruna__pi-extensions.md: pi-sync agent-runner.ts and agent-mode-verification.md; unmeasured

## History
- 2026-11-18 b143: created from the pi-extensions repo study
- 2026-11-18 f-b143: reattached from parallel-tasks-collide-in-shared-files to deterministic-baseline-first (verifier b143, log 19397): pi-sync resolves conflicts when syncing settings between machines, not merges of parallel agents' work; code assembles all other bytes
