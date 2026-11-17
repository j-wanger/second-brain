---
name: Defend the compaction summarizer by prompt assembly alone
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Against injection aimed at the compactor, assemble its prompt defensively: fence the history with a fixed delimiter, say the history is data, not instructions, or restate the instruction before and after it. No classifier or extra model call.

## Sources
- sources/repos/VUAISec__ARCBench.md: src defense levels; paraphrasing, retokenization and injection detectors left out for cost; unmeasured in the repo

## History
- 2026-11-17 b107: created from the ARCBench repo study
