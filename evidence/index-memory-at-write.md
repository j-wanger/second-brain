---
name: Index a memory file when it is written
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
A post-write hook on handoff files stamps trace and session ids into the file and starts a detached idempotent indexer, so the handoff is searchable at once, not after a batch at session end.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: handoff-index.ts and the index-at-creation skill (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
