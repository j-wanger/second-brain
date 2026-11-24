---
name: Block a stop while the workflow says a step is pending
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stop hook checks the workflow state; if the agent stops while a step is still due, it blocks the stop so the agent resumes, except listed legitimate pauses such as a user dialog or a step in flight.

## Sources
- sources/repos/nirecom__agents.md: hooks/stop-premature-stop-guard.js (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
- 2026-11-23 b178: finding stop-block-on-pending-plan-overreached attached as evidence- (planning-with-files removal lens)
