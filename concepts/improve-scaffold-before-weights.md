---
name: Scaffold edits keep credit traceable; weight edits hide it
aliases: [scaffold over weights, theta versus Sigma]
kind: principle
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: unattributed-results, role: also}
relations:
  - {to: ablation-ladder, type: supports, why: "scaffold edits can be removed one at a time and scored, so their credit can be measured; weight edits cannot"}
---
When an agent improves itself from its own runs, scaffold edits (prompts, memory, tools, control logic) are fast and reversible and keep credit traceable; weight edits hide which change earned a gain.

## Implementations
- notes/items/arxiv-org-abs-2607-13104.md: a survey of self-improving agents models an agent as weights plus scaffold and states this as a design claim (unmeasured)

## History
- 2026-11-16 b67: created from the self-improving agents survey; no idea compared improving the scaffold with improving the weights
- 2026-11-17 f-b67: statement and name reworded (verifier b67, log 10507): the survey states a comparison, not an order; 'before the model weights' was a sequencing rule the source does not give
