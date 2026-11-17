---
name: Concurrent sessions sharing a fixed temp path clobbered a file
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
A transcript check found 6 genuine write-then-restore pairs through fixed temp paths in a 59 MB corpus; in one, a concurrent session reused the path, so the restore wrote another package's manifest into the repo.

## Sources
- sources/repos/YawLabs__ctxlint.md: one corpus; no false-positive rate stated

## History
- 2026-11-17 b108: created from the ctxlint repo study
