---
name: Query-blind output compression broke a pipe and drew repeat searches
kind: finding
attached_to:
  - {to: shortened-context-keeps-next-action, as: evidence+}
---
Query-blind lossy output compression made `git ls-files | wc -l` return 126 instead of 759 in every run. Over 4,827 characterization tool calls, repeat searches were 36% of the compressor arm's searches against 31% at baseline; failed-task transcripts blame re-grepping.

## Sources
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: compressor analysis over 4,827 tool calls; the repeat-rate attribution comes from transcripts of failed count tasks

## History
- 2026-11-17 b102: created from the PointFive context-optimization benchmark
- 2026-11-17 f-b102: restated (verifier b102, log 14666): 31% and 36% are arm-wide rates over all characterization tool calls; only the re-grepping attribution comes from failed count tasks
