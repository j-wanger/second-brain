---
name: Admit parallel writers by declared change intent
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Before coding, each worker declares a change intent: base revision, typed resources (files, symbols, line regions) and operations marked committed or contingent. Admission runs over one shared authority state; every input is fingerprinted, and a stale plan raises an error.

## Sources
- notes/items/arxiv-org-abs-2608-00947.md: Claim Plane sections 2.1-2.2, compute_shared_admission; SQLite with WAL, leases and fencing tokens

## History
- 2026-11-17 b84: created from Claim Plane
