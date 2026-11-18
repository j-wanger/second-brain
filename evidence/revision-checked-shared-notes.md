---
name: Shared notes take writes only at the read revision
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
---
Workers update a shared note only by naming the revision they read; a stale write gets a conflict with the current revision and no merge is inferred. Formal attempt records come from the controller, never worker-supplied scores.

## Sources
- sources/repos/proteus-evolve__Proteus.md: docs/V1_SHARED_KNOWLEDGE.md and proteus/knowledge/store.py; operation ids make retries idempotent; unmeasured

## History
- 2026-11-18 b150: created from the Proteus repo study
