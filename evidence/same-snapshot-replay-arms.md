---
name: Replay from one snapshot with placebo and control-edit arms
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Restore one snapshot and rerun with paired seeds across arms: original, the target sentence swapped for matched-length neutral filler, deleted, a count-matched edit elsewhere, and full history, separating 'this sentence matters' from 'any edit matters'.

## Sources
- notes/items/arxiv-org-abs-2611-06545.md: four reruns per arm; exact sign test on per-source rates
- sources/repos/Chuw1__handoff-audit.md: the repo's replay harness; all arms of one sample share one successor seed, with a true-claim and a no-compaction arm

## History
- 2026-11-16 b43: created from When Do Summaries Become Instructions?
- 2026-11-17 b90: Sources line from the handoff-audit repo
