---
name: "Model judges matched a blocker checker except on the owner field"
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Five blind model judges matched a blocker checker, which mixes generator flags with string extraction, on 93% overall but only 65% on the responsible-owner field.

## Sources
- notes/items/arxiv-org-abs-2608-24569.md: the checker mixes generator flags with deterministic string extraction

## History
- 2026-11-16 b42: created from the handoff blocker-erosion paper
- 2026-11-16 f-b42: statement corrected and moved from deterministic-baseline-first to check-the-scoring-instrument (verifier b42, log 5949): the checker partly relies on model flags, and agreement does not show code beat the judges
- 2026-11-19 b169: moved from check-the-scoring-instrument to no-weighted-composite-score (consolidation): 93% overall agreement hid 65% on one field, the average hiding a class
