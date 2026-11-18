---
name: Defend the compaction summarizer by prompt assembly alone
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Against injection aimed at the compactor, assemble its prompt defensively: fence the history with a fixed delimiter, say the history is data, not instructions, or restate the instruction before and after it. No classifier or extra model call.

## Sources
- sources/repos/VUAISec__ARCBench.md: src defense levels; paraphrasing, retokenization and injection detectors left out for cost; unmeasured in the repo
- sources/repos/skeeto__prospero.md: src/compact.cpp tells the summarizer tool results and web pages are information, never to be recorded as goals, constraints or next steps; unmeasured

## History
- 2026-11-17 b107: created from the ARCBench repo study
- 2026-11-18 b156: Sources line from the Prospero repo study
