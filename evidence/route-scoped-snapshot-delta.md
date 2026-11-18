---
name: Diff snapshots only within a route, emitting lines the agent can act on
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Cache snapshots per session, scope and mode, dropped on a route change so no cross-page delta is returned. Key diff lines without element refs, but emit each original line with its ref so the agent can act on it.

## Sources
- sources/repos/reticlehq__reticle.md: server/src/surface/tools/read/snapshot-delta.ts; focus moves reported separately (unmeasured)

## History
- 2026-11-18 b152: created from the Reticle repo study
