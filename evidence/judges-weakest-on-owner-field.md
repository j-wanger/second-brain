---
name: "Model judges matched a code checker except on the owner field"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Five blind model judges matched a deterministic blocker checker on 93% overall but only 65% on the responsible-owner field.

## Sources
- notes/items/arxiv-org-abs-2608-24569.md: the checker mixes generator flags with deterministic string extraction

## History
- 2026-11-16 b42: created from the handoff blocker-erosion paper
