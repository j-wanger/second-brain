---
name: Filter patches by regression and reproduction tests, then vote
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Select among sampled patches by keeping those with fewest regression failures, then those passing the reproduction test, then a majority vote over syntax-normalized patches.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: rerank.py majority_voting

## History
- 2026-11-16 b49: created from Agentless
