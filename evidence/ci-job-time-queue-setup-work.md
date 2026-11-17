---
name: Split each CI job's time into queue, setup and work
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
From one call to the jobs endpoint, split each CI job into queue (created to started), setup (job start to test-step start) and test step, and find the longest job, before choosing what to speed up.

## Sources
- notes/items/gh-kesin11-actions-timeline.md: the arithmetic behind actions-timeline's Gantt chart, rerun by hand with the API

## History
- 2026-11-16 b46: created from actions-timeline
