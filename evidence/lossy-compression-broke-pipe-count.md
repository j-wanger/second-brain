---
name: Query-blind output compression broke a pipe and drew repeat searches
kind: finding
attached_to:
  - {to: shortened-context-keeps-next-action, as: evidence+}
---
Query-blind lossy output compression made `git ls-files | wc -l` return 126 instead of 759 in every run, and on failed count tasks repeated searches rose to 36% from 31% as the agent re-grepped.

## Sources
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: compressor analysis over 4,827 tool calls; the repeat-rate attribution comes from transcripts of failed count tasks

## History
- 2026-11-17 b102: created from the PointFive context-optimization benchmark
