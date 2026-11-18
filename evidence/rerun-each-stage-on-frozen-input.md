---
name: Attribute losses by re-running each stage on its frozen input
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Freeze one production run of a multi-step pipeline as a snapshot of what each step received, then re-run each step alone on its frozen input with production code, counting which known bugs survive it, so a loss is that step's.

## Sources
- sources/repos/kodustech__kodus-ai.md: evals/funnel/stage-run.js and README (unmeasured)

## History
- 2026-11-18 b136: created from the kodus-ai repo study
