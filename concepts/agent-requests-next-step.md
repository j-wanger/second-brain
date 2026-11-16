---
status: dropped
dropped_why: "not a concept: a loop-plumbing detail lifted to a pattern (hub review v2, signed off)"
name: The agent asks for its next step
aliases: [heartbeat chaining]
kind: pattern
parent: null
relations: []
---
The loop runs on events, and the agent itself signals, with each action, whether it needs another step before control returns to the user.

## Implementations
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT function calls set request_heartbeat=true to chain another inference step

## History
- 2026-11-15 b1: created from MemGPT
- 2026-11-16 s2: dropped in hub review v2
