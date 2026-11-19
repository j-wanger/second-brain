---
name: Shrink fields, then keep the first and last steps, to fit a judge
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
To fit a long agent trajectory into a model judge, cut observation and action fields (10000 and 5000 characters, times 0.7 per pass, floor 1000), then keep the first and last 40% of steps, and record what was cut.

## Sources
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: analyze_reproducers.py, context cap 480000 characters

## History
- 2026-11-17 b86: created from the study's supplementary repo
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): fits a trajectory part into one judge call
- 2026-11-19 f-b169: verifier b169 (log 22654): moved from assemble-one-shot-prompt-by-part to reduce-bulky-input-before-the-model-reads-it (technique): shrinking one bulky trajectory, keeping its edges, before a judge reads it
