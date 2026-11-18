---
name: Fit a past trace by blanking its largest observations first
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
To fit a previous attempt's trace into 1600 tokens, replace its largest tool observations first with a placeholder, keeping every thought and action line; the agent also halts once its prompt exceeds 3896 tokens.

## Sources
- sources/repos/noahshinn__reflexion.md: truncate_scratchpad in hotpotqa_runs/agents.py

## History
- 2026-11-18 b144: created from the Reflexion repo
