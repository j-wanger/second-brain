---
name: Key the code index by content hash and tag it per branch
kind: technique
attached_to:
  - {to: incremental-index-work-bounded-by-new-content, as: technique}
---
Key each indexed file by its content hash and tag entries per branch, so a branch switch re-indexes only content not already held; mark a file indexed only from per-file progress, so an interrupted run records no false progress.

## Sources
- sources/repos/continuedev__continue.md: core/indexing/README.md; unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
