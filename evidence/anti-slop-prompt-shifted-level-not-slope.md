---
name: A quality prompt lowered the start, not the decay
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
An anti-slop prompt cut initial verbosity by about a third and erosion by up to 62%, but did not slow degradation per checkpoint.

## Sources
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: SlopCodeBench section 3.4
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md: the paper abstract as read by the note: quality guidance cut initial verbosity and erosion by up to a third but did not change degradation rates
- notes/items/gh-sprocketlab-slop-code-bench.md: the arXiv abstract as read by the note: guidance cut the starting level by up to a third, not the rate of decay

## History
- 2026-11-16 b11: created from Measuring Code Sloppiness
- 2026-11-16 b14: Sources line from the SlopCodeBench post; statement unchanged
- 2026-11-16 b15: Sources line from the SlopCodeBench repo study; statement unchanged
