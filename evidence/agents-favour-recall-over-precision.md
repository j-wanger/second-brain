---
name: Coding agents traded precision for recall in context retrieval
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
On a 500-instance verified split, coding agents traded precision for recall in what code they retrieved: file coverage 0.799 at precision 0.346, 0.656 at 0.398, and 0.576 at 0.496.

## Sources
- sources/repos/EuniAI__ContextBench.md: docs/source/leaderboard.rst; backbones per agent not stated; the repo shows only an excerpt of the 1,136-task study

## History
- 2026-11-17 b92: created from the ContextBench repo study
