---
name: A frozen lite eval profile read about 0.04 higher than the full one but kept two models' order
kind: finding
attached_to:
  - {to: subset-stratified-by-past-outcome, as: evidence+}
---
On one bare agent harness, a frozen lite eval profile (15, 11 and 10 tasks per category, three rollouts) scored two models 0.398 and 0.370 micro avg@k against 0.359 and 0.326 on the full profile, keeping their order.

## Sources
- sources/repos/langchain-ai__deepagents.md: libs/evals/UNIFIED_SCORECARD.md; only two models have both profiles; full runs from other dates and harness commits; one full arm counted 14 of 246 errored trials as failures; the repo states no lite-versus-full fidelity claim

## History
- 2026-11-23 b179: created from deepagents note item 29 (measurement lens)
