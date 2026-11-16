---
name: "A frozen policy accepts, rejects only on a cited counterexample, else review"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A frozen deterministic policy sets each candidate rule to accepted, review or rejected; rejection needs a cited current counterexample, and anything unclear goes to review.

## Sources
- notes/items/arxiv-org-abs-2610-07757.md: RepoNorm unified/policy.py

## History
- 2026-11-16 b33: created from RepoNorm
