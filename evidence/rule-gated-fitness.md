---
name: Zero fitness on any rule violation; size only breaks ties
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Fitness is 0 if any mandatory rule is violated, else validation score minus 1e-6 x tokens / |D_val|, so size only breaks ties; a no-harm gate zeroes candidates whose per-skill mean falls more than 0.02 below the seed.

## Sources
- notes/items/arxiv-org-abs-2610-31972.md: Sec. 2.4

## History
- 2026-11-16 b19: created from the reproducible offline eval paper
