---
name: Block stopping while any todo item is open
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stop hook reads the latest todo state from the transcript and blocks stopping while any item is not completed, listing the open items back to the agent.

## Sources
- sources/repos/carlrannaberg__claudekit.md: cli/hooks/check-todos.ts; unmeasured

## History
- 2026-11-17 b117: created from the claudekit repo study
- 2026-11-23 b178: finding stop-block-on-pending-plan-overreached attached as evidence- (planning-with-files removal lens)
