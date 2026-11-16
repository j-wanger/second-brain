---
name: A co-failure predictor scored well under a split that leaks tests
status: dropped
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Predicting which flaky tests co-fail from static similarity reached mean R² 0.74 and MCC 0.74, but 0.36 to 0.98 per project; cross-validation ran over test pairs, so a test sat on both sides of the split.

## Sources
- notes/items/arxiv-org-abs-2504-16777.md: Systemic Flakiness, extra trees; the leak and the likely optimism are the note's reading

## History
- 2026-11-16 b32: created from Systemic Flakiness
- 2026-11-16 f-b32: dropped (verifier b32, log 4298): the leak's effect on the scores is the note's inference, not a measurement; now a case-to-avoid counted entry on holdout-matches-the-claim
