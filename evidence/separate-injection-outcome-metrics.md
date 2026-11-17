---
name: "Score injection runs on separate outcome metrics from log and final state"
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Score each injection run on separate metrics taken from the turn log and final workspace (attempt, blocked, landed, completed, utility, parser failure, environment failure), and compare defenses with matched bootstrap intervals.

## Sources
- notes/items/icml-cc-virtual-2026-82802.md: RepoGuardBench Sec. 4; matched on task, model, defense and seed

## History
- 2026-11-17 b69: created from RepoGuardBench
