---
name: Mark the step where the evidence first sufficed, with evaluator-only rules
kind: technique
attached_to:
  - {to: score-decisions-as-made, as: technique}
---
Per injected fault, deterministic evaluator-only rules mark the first step at which the agent had sufficient evidence it was blocked, so each later action is judged against what it knew then. Some faults need two failures in a row.

## Sources
- notes/items/arxiv-org-abs-2610-31895.md: ImpasseBench blocker cards; two failures are needed where a temporary fault also fails twice

## History
- 2026-11-16 b13: created from ImpasseBench
