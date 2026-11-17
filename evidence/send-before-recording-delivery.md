---
name: Send a nudge before recording it as delivered
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Send a feedback message first, then update in-memory dedupe, then persist the delivered record. A persist failure then costs one extra nudge after a restart, while persisting first and crashing mid-send would silently lose a real nudge.

## Sources
- sources/repos/OrchestratorInc__agent-orchestrator.md: reactions.go comment on the order; unmeasured

## History
- 2026-11-17 b101: created from the agent-orchestrator repo study
