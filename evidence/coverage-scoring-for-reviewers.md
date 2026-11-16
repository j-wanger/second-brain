---
name: Score a reviewer by which reference issues its comments cover
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A judge maps each generated comment to every reference issue in the same file it covers; one comment may cover many. For precision, a comment counts only if it covers a reference no earlier comment covered.

## Sources
- notes/items/gh-alibaba-aacr-bench.md: judge.py and the metric-migration doc; the older hard line-distance gate was dropped

## History
- 2026-11-16 b36: created from AACR-Bench
