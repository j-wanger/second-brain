---
name: Rerun spread differs from the single-run interval
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Across ten seeds of one 7B model, seed standard deviation sat well below the single-model 95% interval: HumanEval (164 items) 1.11 against 3.98, COPA (100 items) 2.15 against 8.30.

## Sources
- notes/items/arxiv-org-abs-2406-10229.md: Madaan et al., section 3.2; pretraining seeds with fixed data order, so an agent run at nonzero temperature must measure its own floor

## History
- 2026-11-16 b16: created from the benchmark-variance study
