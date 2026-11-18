---
name: Branch every condition from one forked builder state
kind: technique
attached_to:
  - {to: fork-state-per-stage, as: technique}
---
Let the builder produce its first program once, then fork its conversation and program for each condition, so differences between conditions come from the evidence each receives, not builder variance.

## Sources
- sources/repos/besionisrael__assure-harness.md: study/assure/pipeline.py and agents.py fork (unmeasured)

## History
- 2026-11-17 b116: created from the assure-harness repo note
- 2026-11-17 f-b116: moved from ablation-ladder to fork-state-per-stage (verifier b116: forking every variant from one verified state is that idea)
