---
name: Check every scored component was visible to the agent
kind: technique
attached_to:
  - {to: task-instruction-matches-hidden-tests, as: technique}
---
Before scoring, check that each scored component was recoverable from what the agent was shown, so a low score reflects the agent rather than an unfair task.

## Sources
- notes/items/arxiv-org-abs-2603-17104.md: SLUMP exposure audit over components disclosed across a request script

## History
- 2026-11-16 b51: created from SLUMP
- 2026-11-19 b170: moved from measure-checker-on-a-panel to task-instruction-matches-hidden-tests (consolidation): member of the new idea task-instruction-matches-hidden-tests: checks every scored part is stated to the agent before scoring
