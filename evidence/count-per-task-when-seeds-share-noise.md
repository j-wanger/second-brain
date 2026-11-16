---
name: Check seed repeats are independent before counting discordant cells
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Before counting discordant cells, check that seed repeats of one task are independent. If grader noise is shared per seed, count per task: 19 to 0 cells (p near 4e-6) became 11 to 0 instances (p near 1e-3).

## Sources
- notes/items/arxiv-org-abs-2606-22417.md: the note author's step after finding seed flips shared across arms in the released DB (see seed-flips-shared-across-arms); not from the paper

## History
- 2026-11-16 f-b17: created from Code Isn't Memory (verifier b17 missed item: the batch kept only the observation, not the procedure)
