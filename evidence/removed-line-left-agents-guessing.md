---
name: Removing a stale line instead of correcting it left agents guessing
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: mixed}
---
Removing a stale instruction line, rather than correcting it, cut dead-path use to 1/80 and 20/80 (from 78/80 and 55/80) but not to 0: agents guessed the old folder from the layout.

## Sources
- notes/items/arxiv-org-abs-2611-09802.md: Table II; supports stale being worse than none, and limits retiring without a correct replacement

## History
- 2026-11-16 b34: created from the stale instruction files study
- 2026-11-18 x: attached both for and against drop-stale-before-exposure; now one mixed attachment (owner ruling: mixed type)
