---
name: Removing a correct pointer cost more tokens than leaving a stale one
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: mixed}
---
Removing the correct test command from an instruction file cost the most tokens on that case: 352k, against 278k with the stale line and 303k corrected. Cut unused text, but keep correct pointers on the agent's path.

## Sources
- notes/items/arxiv-org-abs-2611-09802.md: one model, one case

## History
- 2026-11-16 b34: created from the stale instruction files study
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
