---
name: Damaged continuations had the target file but not the decision
kind: finding
attached_to:
  - {to: compaction-carries-the-next-action, as: evidence+}
---
In damaged cases the summary kept the target file and up to 5/5 gold-patch tokens, but the continuing agent searched broadly and never made the edit: it lost the decision and the next action.

## Sources
- notes/items/arxiv-org-abs-2610-31710.md: Compact-Bench section 4.4 traces, for example the lost decision "split must become rsplit"

## History
- 2026-11-16 b59: created from Compact-Bench
