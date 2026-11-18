---
name: A scaling model picked agent architectures well only when given the measured single-agent score
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence-}
---
Given each held-out benchmark-model set's measured single-agent score, a fitted scaling model chose the best of five architectures in 31 of 52 sets; predicting all five options, it chose 21, below always single-agent's 22.

## Sources
- sources/repos/ybkim95__agent-scaling.md: scripts/architecture_selection_eval.py; conditional evaluation with trace-derived coordination summaries fixed at published values, ties credited; predicting all five options gave 21 of 52; the paper note reports 87% of held-out configurations, a different unit of count

## History
- 2026-11-18 b164: created from the agent-scaling repo study
- 2026-11-18 f-b164: statement reworded and attachment changed from evidence+ to evidence- (verifier b164, log 21753): the 31 of 52 needs the measured single-agent score supplied, and with all five options predicted the model picked 21, below always single-agent's 22, a limit on choosing aids per model
