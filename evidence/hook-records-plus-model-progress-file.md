---
name: Carry state in hook-written records and a model-written progress file
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Carry knowledge across compaction and sessions in two channels: hooks append machine-written handoff records (compactions, gate blocks, verdicts) to a state file the model cannot write, and the model rewrites a progress file of current state, decisions and rejected approaches.

## Sources
- sources/repos/nirecom__agents.md: state-handoff-record.md, progress-file.md; subagents never write the progress file (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
