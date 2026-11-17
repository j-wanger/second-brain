---
name: Test seeds clustered by item with an exact sign-flip
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
When each item runs several seeds, sum each item's discordant seeds into one signed score and run an exact sign-flip test over items, with Holm across preregistered comparisons. Pooled McNemar over item-seed cells over-counts evidence.

## Sources
- notes/items/arxiv-org-abs-2608-20664.md: App. E; E.4 shows the pooled test over-counts
- notes/items/gh-rohithreddybc-agentstats.md: agentstats' paired_diff: a task-level sign-flip permutation test on per-task mean differences, exact by enumeration at 15 tasks or fewer, beside a paired task-cluster bootstrap
- notes/items/arxiv-org-abs-2610-11464.md: pooled McNemar across seeds is called anti-conservative since tasks repeat; a task-level sign-flip test is used instead

## History
- 2026-11-16 b18: created from DreamBench-SWE
- 2026-11-16 b23: Sources line from agentstats; statement unchanged
- 2026-11-16 b56: Sources line from the evolved-grader paper; statement unchanged
