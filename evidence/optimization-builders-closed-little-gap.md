---
name: Builders optimizing a starter agent closed little of the gap on held-out scoring
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
On five agent-optimization tasks, where the best dev-scoring snapshot was frozen and scored on the source benchmark's metric, no builder closed more than 5% of the remaining gap on average; the best mean was 4.7, one builder -4.0.

## Sources
- notes/items/arxiv-org-abs-2610-13361.md: Optimization freezes the best dev-scoring snapshot and reports gap closure on the source benchmark's own metric
- sources/repos/VectorSpaceLab__AgentSWE.md: README results table; five builders, all in the Codex harness; README states single builds vary

## History
- 2026-11-17 f-b108: created (verifier b108, missed item): the Optimization result was in the extraction but in no file; beside built-agents-fit-dev-cases
