---
name: Check with an exact table that a split can reach significance
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Before spending runs, tabulate how many discordant items an exact sign test needs: one-sided, at least 5, all one way, for p < 0.05 (five of five gives p = 0.031). Skip splits too small to reach it.

## Sources
- notes/items/gh-kaleidophon-deep-significance.md: the note's arithmetic for splits of about 6 bugs; a table of about 20 lines, not yet built
- notes/items/arxiv-org-abs-2610-28667.md: the study's power table: a perfect two-sided result needs at least 6 informative faults for p = 0.031, and only 12 of 46 seeded faults were informative
- notes/items/aclanthology-org-p18-1128.md: the note's arithmetic: one-sided exact test at alpha 0.05 needs at least 5 of 5 discordant wins, so small splits miss many real gains
- notes/items/arxiv-org-abs-2602-16763.md: the note's arithmetic: two-sided, an exact sign test needs at least 6 discordant items all one way for p below 0.05; count this before trusting verdicts on a small split

## History
- 2026-11-16 b22: created from deep-significance
- 2026-11-16 b27: Sources line from the independent verifier study
- 2026-11-17 b76: Sources line from the Hitchhiker's Guide to significance testing
- 2026-11-17 b76: Sources line from the benchmark saturation study; statement unchanged
