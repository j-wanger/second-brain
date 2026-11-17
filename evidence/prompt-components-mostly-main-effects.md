---
name: Prompt component effects were mostly main effects
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Over all 32 subsets of five prompt components, a main-effects regression explained R² 0.916 and beat a pairwise model on BIC; 183 of 325 triples violated submodularity, but that rate's interval overlaps 50%.

## Sources
- notes/items/arxiv-org-abs-2605-05716.md: section 6; the non-submodularity claim rests on one selection-biased seed on GSM8K at 8B

## History
- 2026-11-17 b80: created from the prompt-component factorial study
