---
name: A rubric's objections to test-passing patches were real about half the time
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
Rubric scores separated test-passing from failing patches at ROC-AUC 0.886; where tests passed but the rubric scored low, 54% of its objections were real problems and 46% noise. Both labels came from a model judge.

## Sources
- notes/items/arxiv-org-abs-2601-04171.md: section 4.2; noise was over-specification and redundancy

## History
- 2026-11-16 b50: created from Agentic Rubrics
