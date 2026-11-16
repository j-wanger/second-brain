---
name: "Store each mined rule with scope, condition, strength and pinned evidence"
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Represent a mined repository rule as rule, path-glob scope, condition and exception, with a strength (required, recommended, observed) and evidence pinned by path, lines, sha256 and commit.

## Sources
- notes/items/arxiv-org-abs-2610-07757.md: RepoNorm section 3, benchmark/norms.json

## History
- 2026-11-16 b33: created from RepoNorm
