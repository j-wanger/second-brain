---
name: Detect loops by streaks of normalized base commands
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Reduce each action to a base command (strip env assignments, keep the last part of an && chain, take the first token), fold grep, find and file view into one navigation class, and flag long same-class streaks.

## Sources
- notes/items/arxiv-org-abs-2602-22124.md: SWE-Protege App. D.2; as an RL penalty it fired at a first streak of 15, later streaks of 8
- sources/repos/pepealonso95__TDAD.md: TDAD variant warns after 4 consecutive find, grep or ls commands, the same command 3 times in the last 5, or 2 import attempts in the last 3, naming a different action

## History
- 2026-11-17 b74: created from SWE-Protege
- 2026-11-18 b148: Sources line from the TDAD repo study
