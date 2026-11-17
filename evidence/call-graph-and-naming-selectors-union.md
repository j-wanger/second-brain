---
name: Call-graph and naming test selectors found different fix tests
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
For 67 fix commits, a depth-2 call-graph walk selected the fix's own test 61% of the time, the naming convention 57%, and their union 85%, while running a median 2.3% of the suite.

## Sources
- notes/items/arxiv-org-abs-2611-06950.md: Section 5.5; ground truth is partly circular

## History
- 2026-11-17 b82: created from the KG-AST budgeted CI and review paper (arXiv 2611.06950)
