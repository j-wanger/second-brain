---
name: The tail of a full CI job log held cleanup, not the failure
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
On three full CI job logs, the last 200 lines ended in post-job cleanup and a runner warning, with no failure in them.

## Sources
- notes/items/arxiv-org-abs-2605-28876.md: the note's measurement on one project's exported Windows job logs, about 200k tokens each

## History
- 2026-11-17 b84: created from LogDx-CI
