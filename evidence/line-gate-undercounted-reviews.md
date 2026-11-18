---
name: A hard line-distance match undercounted correct review findings
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Model reviewers routinely anchor the right issue to a neighbouring line, so a scorer that requires an exact or near line match counts correct findings as misses.

## Sources
- notes/items/gh-alibaba-aacr-bench.md: the benchmark's reason for dropping its line-distance gate; observed, no count
- sources/repos/alibaba__aacr-bench.md: metric-migration doc drops the line filter because reviewers anchor the right issue to a neighbouring line; observed, no count

## History
- 2026-11-16 b36: created from AACR-Bench
- 2026-11-17 b112: Sources line from the aacr-bench repo study
