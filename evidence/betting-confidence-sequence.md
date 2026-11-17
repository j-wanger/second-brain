---
name: Build an anytime-valid interval from hedged bets per candidate mean
kind: technique
attached_to:
  - {to: sequential-test-trades-samples, as: technique}
---
For each candidate mean on a grid, run hedged up and down log-wealth bets with capped sizes; reject a candidate forever once its wealth reaches 1/alpha. The interval is the surviving range, valid however often it is checked.

## Sources
- notes/items/icml-cc-virtual-2026-80000.md: CELEUS's EValueCS class, Ville's inequality

## History
- 2026-11-17 b78: created from CELEUS
