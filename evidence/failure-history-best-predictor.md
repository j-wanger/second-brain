---
name: A test's own failure history best predicted its next failure
status: dropped
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
In a learned test-selection model, historical test failure rate was the strongest feature (1.37); path-token similarity (0.33) and author count (0.30) hurt the model and were dropped.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: Table I feature ablation; Facebook scale, no code released

## History
- 2026-11-16 b32: created from Predictive Test Selection
- 2026-11-16 f-b32: dropped (verifier b32, log 4260): failure history as a predictor does not bear on judging checks by whether findings are acted on; no idea covers predicting a check's next failure from its history
