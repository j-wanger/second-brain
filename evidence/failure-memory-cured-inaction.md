---
name: Failure memory mostly got retries to act
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence+}
---
Plain retries edited no source file 30.9% of the time against 13.8% with the failure transcript; when retries did edit, 94-98% touched a file the reference fix changes, in every arm.

## Sources
- notes/items/arxiv-org-abs-2610-41433.md: post hoc; the tight budget makes many failures budget exhaustion

## History
- 2026-11-16 b52: created from the failure-memory study
