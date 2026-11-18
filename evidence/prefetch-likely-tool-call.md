---
name: Call a near-certain tool in code and remove it from the menu
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: memory-timing-schedule, as: technique}
---
If the model will very likely call a tool, call it deterministically, put the result in context, and remove that tool from the model's choices.

## Sources
- notes/items/gh-humanlayer-12-factor-agents.md: appendix 13; unmeasured

## History
- 2026-11-16 b60: created from the 12-Factor Agents repo study
- 2026-11-17 b131: Sources line from the 12-factor agents repo study
- 2026-11-18 f-b131: humanlayer__12-factor-agents line removed (verifier b131, log 18141): same appendix of the same repository cited twice
