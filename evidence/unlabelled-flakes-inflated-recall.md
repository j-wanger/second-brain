---
name: Without a flake label, a selection model's recall looked inflated
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Flaky failures outnumbered real ones about four to one; trained and scored without a flake label, a test-selection model looked like 0.9 test recall but really had 0.7.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: Sections V and VI-C; the replication's data had no flaky tests, so this is unreplicated

## History
- 2026-11-16 b32: created from Predictive Test Selection
