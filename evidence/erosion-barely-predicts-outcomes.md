---
name: Erosion barely predicted later pass rate; line count did better
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence-}
---
Erosion barely correlated with next-checkpoint pass rate (-0.018) and weakly with next-checkpoint cost (0.167); plain line count correlated more strongly with both (-0.212 pass, 0.502 cost).

## Sources
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: SlopCodeBench appendix B.3, Table 6
- notes/items/arxiv-org-abs-2603-24755.md: the paper's appendix B.3, across nine variants

## History
- 2026-11-16 b11: created from Measuring Code Sloppiness
- 2026-11-16 b51: Sources line from the SlopCodeBench paper; statement unchanged
