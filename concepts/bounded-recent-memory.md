---
name: Keep only the latest lessons in working memory
aliases: [sliding-window memory]
kind: pattern
parent: keep-loaded-context-small
hubs:
  - {hub: agent-memory, edge: used_for, part: "what carries between retries in one task", conditions: "within one task; no evidence of cross-task transfer", evidence: "Reflexion buffer 1 to 3 entries, effectively 1 in code", cost: "loses older diagnoses"}
relations:
---
Across retries of one task, carry a small window of the latest diagnoses as content, not a growing log. The most recent lesson is the useful one.

## Implementations
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion caps reflections at 1 to 3; each retry in code sees only the latest one

## History
- 2026-11-15 b1: created from Reflexion, partial overlap with small-always-loaded-layer
- 2026-11-15 s1: placed under new parent keep-loaded-context-small; overlap with small-always-loaded-layer dropped (shared part is the parent); statement cut to what it adds
