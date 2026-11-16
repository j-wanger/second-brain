---
name: Report co-failing tests on one line with causes and run time
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When a CI run has two or more failing tests, print them together on one line with each one's cause field (timeout, exit code, signal) and the run's wall time against baseline, so a shared cause gets one class fix.

## Sources
- notes/items/arxiv-org-abs-2504-16777.md: the note's proposal; inferred, unmeasured

## History
- 2026-11-16 b32: created from Systemic Flakiness
