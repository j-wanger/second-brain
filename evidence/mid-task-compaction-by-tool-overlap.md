---
name: Flag a compaction as mid-task when tools repeat across it
kind: technique
attached_to:
  - {to: score-resumption-after-handoff, as: technique}
---
Mark a compaction boundary as mid-task, where the agent likely lost working context and repeats work, when at least 2 tool names from the 10 calls before it reappear in the 5 calls after it.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/signals/context.go; thresholds unmeasured

## History
- 2026-11-17 b134: created from the agentsview repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to score-resumption-after-handoff (consolidation): detects where work must be redone after a mid-task context loss
