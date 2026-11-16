---
name: Prompt candidates that grew long regressed
aliases: [prompt bloat]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In one prompt-optimization run, candidates that grew to 3261 words regressed, and Pareto selection rejected them.

## Sources
- notes/items/arxiv-org-abs-2610-12601.md: candidates 5 and 6; one run

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper
