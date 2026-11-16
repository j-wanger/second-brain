---
name: Agent token cost tracks turn count because history is resent
aliases: [turns drive tokens]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Token growth across harness releases came from more turns (about +18%) and a slightly bigger initial prompt (about +8%); tokens tracked turns at rho 0.941 because the full history is resent each turn.

## Sources
- notes/items/arxiv-org-abs-2607-03691.md: one harness, one model

## History
- 2026-11-16 b10: created from the harness-evolution study
