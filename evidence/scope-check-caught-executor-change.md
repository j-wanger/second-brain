---
name: A scope check run by another agent caught the executor's one undeclared change
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
In a gated agent workflow, the constrained executor left one undeclared change across nine features, and the scope check run by a different agent caught it.

## Sources
- notes/items/arxiv-org-abs-2611-05094.md: executor results in the spec-driven workflow audit

## History
- 2026-11-16 b62: created, from arXiv 2611.05094
