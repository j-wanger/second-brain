---
name: Test seeds clustered by item with an exact sign-flip
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
When each item runs several seeds, sum each item's discordant seeds into one signed score and run an exact sign-flip test over items, with Holm across preregistered comparisons. Pooled McNemar over item-seed cells over-counts evidence.

## Sources
- notes/items/arxiv-org-abs-2608-20664.md: App. E; E.4 shows the pooled test over-counts

## History
- 2026-11-16 b18: created from DreamBench-SWE
