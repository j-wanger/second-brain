---
name: Compact a late-arriving history by replaying threshold crossings
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When a long history arrives at once, feed its messages in order and compact at each threshold crossing, using the same size estimator as the live trigger, so the result matches what incremental compaction would have produced.

## Sources
- sources/repos/nguyenvuthientrang__cliffcompaction.md: engine.py; a mismatched estimator compacts at the wrong depths

## History
- 2026-11-18 b144: created from the CliffCompaction repo
