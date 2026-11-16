---
name: Binary tournament that overwrites the loser
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Draw two units, mutate a copy of the winner and overwrite the loser; score fitness on a fresh random batch of 100 training questions each time. Population 50, 1-2k evaluations per run; no significance test, so noisy wins are accepted.

## Sources
- notes/items/arxiv-org-abs-2309-16797.md: Promptbreeder Sec. 3 and App. I

## History
- 2026-11-16 b29: created from Promptbreeder
