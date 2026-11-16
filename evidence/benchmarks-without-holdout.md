---
name: Many agent benchmarks had no holdout, and a top agent hardcoded one
aliases: [no-holdout benchmarks]
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Of 17 agent benchmarks surveyed, 7 had no holdout set. On one web benchmark, the top agent hardcoded site-specific URL policies.

## Sources
- notes/items/arxiv-org-abs-2407-01502.md: Section 5, Table 1

## History
- 2026-11-16 b9: created from AI Agents That Matter
