---
name: Two parallel lanes reading one work duplicated its findings until merge
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
When a repository note and its paper's note went to two parallel ingest lanes, each lane created the same two findings; the merge repair caught and merged both pairs (2 merges).

## Sources
- sources/runs/run-planted-batch-b51.md: own run; one split pair, one round

## History
- 2026-11-18 b166: created from own run run-planted-batch-b51
