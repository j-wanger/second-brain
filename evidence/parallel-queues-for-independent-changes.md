---
name: Let independent changes pass each other in the merge queue
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Skip checks the build graph proves a change cannot reach, and run changes that touch disjoint targets in separate queues, so they do not wait on or invalidate each other.

## Sources
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: affected-target analysis and parallel queues; unmeasured

## History
- 2026-11-16 b40: created from Tian Pan's merge-queue post
