---
name: Keep a rule only if responses without it break it
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
Triviality filter: keep a rule only if at least 70% of responses made without it break it; a rule the model already follows untold tests nothing.

## Sources
- notes/items/arxiv-org-abs-2605-06353.md: SEQUOR pipeline/triviality filter for its rule pool; the note reads it as a test for cutting text-only lines
- sources/repos/deep-spin__SEQUOR.md: repo study: the pipeline also requires judges to rate each constraint satisfiable and objective, each filter at a 70 threshold

## History
- 2026-11-17 b84: created from SEQUOR
- 2026-11-17 b121: Sources line from the SEQUOR repo study
