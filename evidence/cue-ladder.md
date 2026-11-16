---
name: Add one cue per step to find what information the agent lacked
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Run a cue ladder: plain request, then an explicit instruction, then a region pointer, then exact spans, one signal added per step; the step where success jumps shows which information the agent was missing.

## Sources
- notes/items/arxiv-org-abs-2607-28887.md: CanItDelete section 4

## History
- 2026-11-16 b33: created from To Add Is Machine, To Delete Is Human
