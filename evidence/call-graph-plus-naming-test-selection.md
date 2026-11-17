---
name: Select tests by a call-graph walk united with the naming convention
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
Walk the name-resolved call graph back from the changed methods to tests at depth 2, and add the tests matched by the FooTest naming convention.

## Sources
- notes/items/arxiv-org-abs-2611-06950.md: Section 5.5 test selector

## History
- 2026-11-17 b82: created from the KG-AST budgeted CI and review paper (arXiv 2611.06950)
