---
name: "Read git history only for a named question, and never let it decide alone"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Fetch git history only when a model names a concrete blocking question, under a 20-command budget; history alone cannot accept or reject, and a merge change counts only when it differs from every parent.

## Sources
- notes/items/arxiv-org-abs-2610-07757.md: RepoNorm temporal_need.py and unified/git_evidence.py; only 2 of 160 reference norms rest on history

## History
- 2026-11-16 b33: created from RepoNorm
