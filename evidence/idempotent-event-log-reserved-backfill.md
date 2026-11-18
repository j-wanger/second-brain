---
name: Idempotent event records with a reserved source for backfill
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Record each event linking a task to a commit, PR or transcript under a deterministic id inserted only if absent, so a hook firing twice is a no-op; reserve one source name for reconstructed events, so readers can exclude backfill.

## Sources
- sources/repos/gastownhall__beads.md: provenance.go and ADR 0003; the record path rejects the reserved name from real producers; unmeasured

## History
- 2026-11-17 b127: created from the beads repo study
