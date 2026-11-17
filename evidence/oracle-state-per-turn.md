---
name: Check a structured state every turn against an exact oracle
kind: technique
attached_to:
  - {to: success-decays-with-horizon, as: technique}
---
Measure horizon decay on synthetic tasks with exact oracles: each turn returns a JSON state the oracle checks, giving per-step accuracy and the first-error step without an LLM judge.

## Sources
- notes/items/arxiv-org-abs-2609-01660.md: code/tasks.py (ledger balances, a variable among distractors, ordered string edits, hop chains); curve shape fit by AIC with Wilson intervals

## History
- 2026-11-17 b77: created from the long-horizon degradation paper
