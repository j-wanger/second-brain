---
name: Fence every write with the claim's lease id
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
A worker claims an agent with a renewed lease, and every write checks the claim's lock id, so a worker that lost its lease cannot save anything and only one writer acts on the agent at a time.

## Sources
- notes/items/gh-omnara-ai-omnara.md: 90 s lease renewed about every 30 s (internal/executionpolicy/policy.go)

## History
- 2026-11-16 b37: created from Omnara
