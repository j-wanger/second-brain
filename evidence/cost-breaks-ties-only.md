---
name: Let cost only break ties among good candidates
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
In prompt selection, a candidate wins if its mean reward gain exceeds one paired SE, or is within one SE and cheaper; in RL, cost only re-ranks successful runs, never a second reward term.

## Sources
- notes/items/arxiv-org-abs-2609-37725.md: clm_icl/evolve.py and stepwise GRPO, Section 4.2

## History
- 2026-11-16 b30: created from Context Language Models
