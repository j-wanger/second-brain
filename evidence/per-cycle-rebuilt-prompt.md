---
name: Rebuild the changing prompt sections every cycle
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Build the agent prompt from fixed sections (role, goals, guidelines, output format) plus sections rebuilt each cycle (state, available tools, gathered information, last command and result), with one model call per cycle and a 40-cycle budget.

## Sources
- notes/items/arxiv-org-abs-2403-17134.md: Section III-C, Table I; hyperparams.json

## History
- 2026-11-16 b58: created from RepairAgent (ICSE 2025)
