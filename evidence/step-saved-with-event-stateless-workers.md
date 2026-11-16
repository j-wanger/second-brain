---
name: Save each agent step with its event in one transaction; workers hold nothing
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Save every model response, tool call and result in one transaction with its timeline event; stateless workers claim one agent, run one step, save it and release the agent, so any worker can continue after a crash.

## Sources
- notes/items/gh-omnara-ai-omnara.md: internal/harness/worker/worker.go; a machine daemon also keeps results in a local outbox replayed until acknowledged

## History
- 2026-11-16 b37: created from Omnara
