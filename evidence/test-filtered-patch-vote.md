---
name: Filter patches by regression and reproduction tests, then vote
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Select among sampled patches by keeping those with fewest regression failures, then those passing the reproduction test, then a majority vote over syntax-normalized patches.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: rerank.py majority_voting
- notes/items/gh-openautocoder-agentless.md: repo study: patches are parsed and unparsed with comments and docstrings stripped before the vote; ties go to the first patch, and with no reproduction pass it falls back to regression-only voting

## History
- 2026-11-16 b49: created from Agentless
- 2026-11-16 b57: Sources line from the Agentless repo study
