---
name: The agent asks for its next step
aliases: [heartbeat chaining]
kind: pattern
state: proposed
hubs:
  - {hub: agent-loop-control, edge: used_for, part: "continue vs hand back control", conditions: null, evidence: "MemGPT design", cost: null}
relations: []
---
The loop runs on events, and the agent itself signals, with each action, whether it needs another step before control returns to the user.

## Implementations
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT function calls set request_heartbeat=true to chain another inference step

## History
- 2026-11-15 b1: created from MemGPT
