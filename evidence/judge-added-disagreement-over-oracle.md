---
name: "A model judge added disagreement where a mechanical oracle existed"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A model judge labelled 253 state-changing actions although a mechanical oracle existed; a human checking 50 labels agreed on 44 (kappa 0.82), so the judge added 12% disagreement code would not have.

## Sources
- notes/items/arxiv-org-abs-2604-04978.md: judge code not released; one human audit of 50 labels

## History
- 2026-11-16 b42: created from the permission-gate stress test
