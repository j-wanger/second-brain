---
name: Keep each candidate's state on disk, out of adversary prompts
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Keep each candidate's state in its own file on disk and take one candidate at a time through the kill rounds, so reasoning written before a kill stays out of the adversaries' prompts.

## Sources
- notes/items/arxiv-org-abs-2604-19049.md: Refute-or-Promote strat.md rules 1-4 and 9

## History
- 2026-11-16 b51: created from Refute-or-Promote
