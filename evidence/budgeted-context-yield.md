---
name: Score a retriever by gold files exposed under a token budget
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Render each ranked file as a path header plus content, pack greedily by rank under token budgets (4k, 8k, 16k, 32k), counting headers and truncating only at the boundary, and score the share of gold files exposed.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: bcy_curve.py, Budgeted Context Yield

## History
- 2026-11-17 b124: created from the Agent Retrieval Bench repo study
- 2026-11-23 b177: recall-missed-budgeted-yield-gap (finding) attached to this technique
