---
name: Shared agent state replayed from an event log with a merge rule per field
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Hold shared task state as an event log projected per field: title, body and state take the newest (timestamp, actor, event id) version, comments are append-only, labels are inserts and removes, and rebuild sorts all events deterministically before replay.

## Sources
- sources/repos/neul-labs__grite.md: projection.rs and store/mod.rs; the README claims set semantics for labels, but a concurrent add and remove resolves by sort order; unmeasured

## History
- 2026-11-18 b143: created from the grite repo study
