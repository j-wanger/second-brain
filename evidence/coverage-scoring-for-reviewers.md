---
name: Score a reviewer by which reference issues its comments cover
kind: technique
attached_to:
  - {to: state-the-score-definition, as: technique}
---
A judge maps each generated comment to every reference issue in the same file it covers; one comment may cover many. For precision, a comment counts only if it covers a reference no earlier comment covered.

## Sources
- notes/items/gh-alibaba-aacr-bench.md: judge.py and the metric-migration doc; the older hard line-distance gate was dropped
- sources/repos/alibaba__aacr-bench.md: judge.py judges each generated comment against all reference comments in its file; greedy dedup for precision

## History
- 2026-11-16 b36: created from AACR-Bench
- 2026-11-17 b112: Sources line from the aacr-bench repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to state-the-score-definition (consolidation): member of the new idea state-the-score-definition
