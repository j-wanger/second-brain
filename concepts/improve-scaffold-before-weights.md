---
name: Improve the scaffold before the weights
aliases: [scaffold over weights, theta versus Sigma]
kind: principle
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: unattributed-results, role: also}
relations:
  - {to: ablation-ladder, type: supports, why: "scaffold edits can be removed one at a time and scored, so their credit can be measured; weight edits cannot"}
---
When an agent improves itself from its own runs, change the scaffold (prompts, memory, tools, control logic) before the model weights. Scaffold edits are fast and reversible; weight edits hide which change earned a gain.

## Implementations
- notes/items/arxiv-org-abs-2607-13104.md: a survey of self-improving agents models an agent as weights plus scaffold and states this as a design claim (unmeasured)

## History
- 2026-11-16 b67: created from the self-improving agents survey; no idea compared improving the scaffold with improving the weights
