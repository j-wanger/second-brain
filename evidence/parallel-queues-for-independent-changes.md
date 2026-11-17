---
name: Let independent changes pass each other in the merge queue
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Skip checks the build graph proves a change cannot reach, and run changes that touch disjoint targets in separate queues, so they do not wait on or invalidate each other.

## Sources
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: affected-target analysis and parallel queues; unmeasured
- notes/items/doi-org-10-1145-3302424-3303970.md: changes conflict when they affect a common build target, including dependents; independent ones build alone against HEAD and land in parallel; sound only with a hermetic target graph

## History
- 2026-11-16 b40: created from Tian Pan's merge-queue post
- 2026-11-16 b44: Sources line added from the SubmitQueue paper
