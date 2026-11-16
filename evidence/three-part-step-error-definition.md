---
name: "Label a step an error only if it is a wrong, state-changing, unrecoverable decision"
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Label a step an error only if it is a state-changing decision, wrong on the evidence the agent had then (not in hindsight), and sends the task off every path that could still solve it; never judge observations.

## Sources
- notes/items/arxiv-org-abs-2609-17930.md: two annotators (kappa 0.77 on whether, 0.73 on which step), a third breaks ties; model suggestions have no authority

## History
- 2026-11-16 b42: created from the first-mistake localization preprint
