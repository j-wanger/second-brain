---
name: A diverse failure sample helped only when the parent was not kept
kind: finding
attached_to:
  - {to: build-on-the-surviving-parent, as: evidence+}
  - {to: reflect-only-on-fixable-failures, as: evidence+}
---
Choosing diverse failures over the first few added +0.061 when each round rewrote the seed, but -0.007 when each round built on the best parent; which failure sample wins depends on what the proposer already holds.

## Sources
- sources/repos/shangliy__lineage-is-memory.md: paper/paper.tex within-row contrasts, gpt-4.1-mini, seven tasks, 10 seeds; surface edit distance; on one task diverse did not win

## History
- 2026-11-18 b155: created from the lineage-is-memory repo study
- 2026-11-18 f-b155: also attached as evidence+ to reflect-only-on-fixable-failures; verifier b155 (log 20662): it is the measured result of diverse-failure-sample-by-shape, the technique under that idea
