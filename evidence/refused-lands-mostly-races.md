---
name: Most refused lands in a parallel-lane repository were races, not red CI
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
In one repository with parallel agent lanes, 86 lands and 41 refused attempts: 18 refusals were "main is not an ancestor" and 8 were conflicts on shared generated files; only 7 were lane CI red and 3 red main.

## Sources
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: the note author's read of the land records; cause attribution to lanes racing is inferred

## History
- 2026-11-16 b40: created from Tian Pan's merge-queue post
