---
name: Measure an agent's memory as visible by default and as reachable
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Count two sizes: what the agent sees by default (the last compaction summary plus its memory directory) and what it could reach (all session transcripts plus the memory directory), and count compaction events from the transcripts.

## Sources
- sources/repos/lunaryan__drift-benchmark.md: evaluation/memory_size.py default_visible against accessible bytes; compact_boundary entries counted

## History
- 2026-11-18 b139: created from the drift-benchmark repo study
