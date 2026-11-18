---
name: Flag a compaction as mid-task when tools repeat across it
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Mark a compaction boundary as mid-task, where the agent likely lost working context and repeats work, when at least 2 tool names from the 10 calls before it reappear in the 5 calls after it.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/signals/context.go; thresholds unmeasured

## History
- 2026-11-17 b134: created from the agentsview repo study
