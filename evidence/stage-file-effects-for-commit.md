---
name: Stage an agent's file changes and let the user commit their effects, not approve command text
kind: technique
attached_to:
  - {to: show-checkable-evidence-not-explanations, as: technique}
---
Approval prompts show commands, not their filesystem effects, so a routine-looking command can authorize hidden changes. Instead, stage the agent's file mutations until the user commits them, so what the user signs off is the effect itself.

## Sources
- sources/web/arxiv-2604-13536.md: YoloFS, from an analysis of 290 public reports and a system evaluation; no user study measured approval accuracy with effects shown against commands shown

## History
- 2026-11-24 b189: created from the YoloFS paper, against show-checkable-evidence-not-explanations
