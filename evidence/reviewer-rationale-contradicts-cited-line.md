---
name: Most over-rejections cited a passing line while claiming tests failed
kind: finding
attached_to:
  - {to: quote-bound-judgment, as: evidence+}
---
Residual reviewer errors were reading errors: the rationale said tests failed while the cited line said they passed. Qwen-2.5-72B did this in 173 of 198 audited over-rejections, despite a prompt saying execution evidence is decisive.

## Sources
- notes/items/arxiv-org-abs-2610-01023.md: Sections 2.9 and 6

## History
- 2026-11-16 b61: created from arXiv 2610.01023
