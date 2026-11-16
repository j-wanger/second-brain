---
name: Plan reviews as a pure function of the head commit and prior runs
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Decide whether to review from the PR head commit and prior review runs alone: a head already approved, marked changes-requested or cancelled is not reviewed again, with at most 3 retries per head.

## Sources
- notes/items/gh-orchestratorinc-agent-orchestrator.md: review planner in one orchestrator; read, not run

## History
- 2026-11-16 b14: created from Agent Orchestrator
