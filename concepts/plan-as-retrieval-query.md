---
name: Query memory with the agent's plan, not the task text
aliases: [plan-based retrieval]
kind: pattern
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "what query finds reusable lessons", conditions: "not ablated against a task-text query", evidence: "Memory Transfer Learning design; top 3 insights by cosine over a 3-4 sentence plan", cost: "one short planning call"}
relations:
  - {to: memory-index-retrieve-read, type: supports, why: "a choice at the retrieve step"}
  - {to: hybrid-retrieval, type: supports, why: "both choose what the retrieval signal is"}
---
Have the agent write a short plan first and retrieve memory with that plan as the query, so lessons match the intended approach rather than the task's surface wording.

## Implementations
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning embeds the agent's plan and appends the top 3 insights once at start

## History
- 2026-11-15 b2: created from Memory Transfer Learning
