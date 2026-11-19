---
name: Estimate tokens pessimistically, count exactly near the budget
kind: technique
attached_to:
  - {to: one-fullness-measure-for-context-actions, as: technique}
---
Budget context with a cheap, pessimistic estimate of 2 characters per token, against a measured median of 3.37, and switch to the model's own tokenizer once the conversation passes 0.2 of the budget.

## Sources
- sources/repos/METR__inspect-agents.md: action_monitor.py, CHARS_PER_TOKEN and COUNT_FROM_SHARE; the measured ratio ranged 2.22 to 4.44 and is not a floor (base64 and shell listings count denser)

## History
- 2026-11-17 b98: created from the METR inspect-agents repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to one-fullness-measure-for-context-actions (consolidation): how the shared fullness measure is estimated, not what is loaded
