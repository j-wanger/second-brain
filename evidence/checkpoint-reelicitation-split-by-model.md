---
name: Re-eliciting the brief at checkpoints helped two models of five
status: dropped
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
Re-eliciting the brief after turns 2 and 4 lowered knows-but-violates for two models (55.4% to 36.0%, 98.7% to 86.8%) but left three near the pressure level; complexity inflation persisted (1.83 vs 1.64).

## Sources
- sources/repos/kruthof__driftbench.md: dataset card; published judge arm only, six-turn horizon

## History
- 2026-11-18 b136: created from the DriftBench repo study
- 2026-11-18 f-b136: dropped (verifier b136, log 18694): restatement-and-monitor-barely-help already stores DriftBench's checkpoint arm; the per-model split moved there as a Sources line and its statement reworded
