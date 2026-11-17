---
name: Detect loops by streaks of normalized base commands
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Reduce each action to a base command (strip env assignments, keep the last part of an && chain, take the first token), fold grep, find and file view into one navigation class, and flag long same-class streaks.

## Sources
- notes/items/arxiv-org-abs-2602-22124.md: SWE-Protege App. D.2; as an RL penalty it fired at a first streak of 15, later streaks of 8

## History
- 2026-11-17 b74: created from SWE-Protege
