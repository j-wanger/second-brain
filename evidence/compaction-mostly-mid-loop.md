---
name: "Most compactions fired mid-loop, not at a user turn"
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Inferred from token drops, 8.8% of 8,058 coding-agent sessions had at least one compaction (Codex 17.4%, Claude 4.4%), and 79.2% of compactions were tool-initiated, in the middle of a loop.

## Sources
- sources/repos/uw-syfi__TraceLab.md: artifacts/session/session_compaction_counts; compactions inferred from token counts with default thresholds, not read from compaction events

## History
- 2026-11-18 b162: created from the TraceLab repo study; context is mostly lost mid-task, while work is in flight
