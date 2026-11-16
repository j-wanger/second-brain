---
name: Half of a stored reasoning trace kept accuracy
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Writing answers from stored reasoning traces cut to 50% showed no significant accuracy drop after Holm correction; content-based stop rules (repetition, first solution code) did not beat fixed truncation.

## Sources
- notes/items/arxiv-org-abs-2610-36952.md: Section 4.3; offline only, open models with visible traces; a 4-gram repetition stop cut only 2-6%

## History
- 2026-11-16 b10: created from the reasoning-cost study
