---
name: Removing exploration, or hiding its outcomes, hurt the allocator
kind: finding
attached_to:
  - {to: evaluate-some-of-what-the-filter-skips, as: evidence+}
---
Removing counterfactual exploration hurt, and keeping it but hiding its feedback also hurt; random discard at a matched rate did worse, and a one-step model allocator without a strategy could not confidently decline, sending most candidates to full evaluation.

## Sources
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc Sec. 5.3 and Appendix D.5

## History
- 2026-11-17 b77: created from EvoAlloc
