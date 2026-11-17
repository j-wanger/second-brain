---
name: Select repair context by model-guided traversal of a runtime call graph
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
Log caller-callee edges from failing runs, walk the graph breadth-first from the test with the model choosing at most k children per node to expand, then keep at most 5 functions plus the roots.

## Sources
- notes/items/arxiv-org-abs-2511-14002.md: Section III-A and Algorithm 1; in the example 264 nodes became 27, then 5

## History
- 2026-11-17 b73: created from the FlakyGuard paper
