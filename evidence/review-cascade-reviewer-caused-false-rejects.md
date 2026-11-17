---
name: In a review cascade the model reviewer caused most false rejections
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Held out, the cascade reached coverage 0.89, catch 0.76 and over-rejection 0.66; a failing kept test rejected with precision 0.82, a passing one accepted with precision 0.30, and the reviewer stage caused 19 of 21 false rejections.

## Sources
- notes/items/arxiv-org-abs-2610-01023.md: Section 6; 0.66 over-rejection is not deployable

## History
- 2026-11-16 b61: created from arXiv 2610.01023
