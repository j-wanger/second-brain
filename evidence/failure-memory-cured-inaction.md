---
name: Failure memory mostly got retries to act
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence+}
---
Plain retries edited no source file 30.9% of the time against 13.8% with the failure transcript; when retries did edit, 94-98% touched a file the reference fix changes, in every arm.

## Sources
- notes/items/arxiv-org-abs-2610-41433.md: post hoc; the tight budget makes many failures budget exhaustion
- sources/repos/Weypher__agent-failure-memory.md: in a larger-model replication (85 failures, 32 tasks), the raw record raised the share of retries editing source over a plain retry after Holm correction, though the predeclared hypothesis was not supported

## History
- 2026-11-16 b52: created from the failure-memory study
- 2026-11-17 b108: Sources line from the study's repo
