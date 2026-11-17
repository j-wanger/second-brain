---
name: Latest-attempt job timestamps break queue arithmetic on reruns
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
On a rerun, reading jobs filtered to the latest attempt showed a job's start time about 1,200 s before its creation time, so queue time computed that way is wrong; read timestamps per attempt.

## Sources
- notes/items/gh-kesin11-actions-timeline.md: a single observation while computing queue time with the jobs API

## History
- 2026-11-16 b46: created from actions-timeline
