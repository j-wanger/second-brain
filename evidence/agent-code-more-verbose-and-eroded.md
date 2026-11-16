---
name: Agent checkpoints were about twice as verbose and eroded as human code
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Agent checkpoints averaged verbosity 0.44 ± 0.18 and erosion 0.68 ± 0.20, against 0.19 ± 0.11 and 0.34 ± 0.22 across 473 human Python repos.

## Sources
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: SlopCodeBench v2 Table 2; Python panel; v1 used a 48-repo panel with different human figures

## History
- 2026-11-16 b11: created from Measuring Code Sloppiness
