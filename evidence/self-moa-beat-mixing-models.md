---
name: Aggregating samples of the single best model beat mixing different models
kind: finding
attached_to:
  - {to: mix-models-only-of-comparable-quality, as: evidence+}
---
Aggregating samples from only the single best model (Self-MoA) beat mixing different models (MoA) by 6.6% on AlpacaEval 2.0 and 3.8% on average across MMLU, CRUX and MATH; mixing different models often lowered average model quality.

## Sources
- sources/web/arxiv-2502-00674.md: single-turn generation and aggregation, not tool-using agents

## History
- 2026-11-24 b187: created; evidence+ on mix-models-only-of-comparable-quality
