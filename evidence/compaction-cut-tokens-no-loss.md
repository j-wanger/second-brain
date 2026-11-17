---
name: Model-written compaction cut prompt tokens 23-59x with no pass loss
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On one easy coding task, model-written compaction cut prompt tokens 23x to 59x with no loss of passes.

## Sources
- notes/items/gh-promtengineer-context-rot-lab.md: 5 runs per cell, three models
- conflicts with: compaction-costs-success-and-tokens
- sources/repos/PromtEngineer__context-rot-lab.md: results_final.txt, 2185K to 37K prompt tokens per run on Flash-Next; the distracting history was irrelevant log reads, so the summary had little to lose

## History
- 2026-11-16 b60: created from the context-rot-lab repo study
- 2026-11-17 b102: Sources line from the context-rot-lab repo note (sources/repos path)
