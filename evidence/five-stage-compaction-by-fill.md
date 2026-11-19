---
name: Escalate context reduction in stages by fill
kind: technique
attached_to:
  - {to: one-fullness-measure-for-context-actions, as: technique}
---
Escalate by context fill: log a warning at 70%, mask old tool results at 80% keeping the last 6, prune old outputs at 85% outside the newest 40_000 tokens, keep only 3 at 90%, summarize with a model at 99%.

## Sources
- sources/repos/opendev-to__opendev.md: compaction/levels.rs, stages.rs and mod.rs; skill, plan and read_file outputs are protected from pruning (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to one-fullness-measure-for-context-actions (consolidation): every compaction stage reads one fill measure
