---
name: Keep only the latest lessons in working memory
aliases: [sliding-window memory]
kind: pattern
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "what carries between retries in one task", conditions: "within one task; no evidence of cross-task transfer", evidence: "Reflexion buffer 1 to 3 entries, effectively 1 in code", cost: "loses older diagnoses"}
relations:
  - {to: small-always-loaded-layer, type: overlaps, why: "shared: what is loaded every turn stays small because of context cost; differs: this keeps recent content, not an index of pointers"}
---
Memory carried between attempts is a small window of the latest diagnoses, not a growing log. The most recent lesson is the useful one.

## Implementations
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion caps reflections at 1 to 3; each retry in code sees only the latest one

## History
- 2026-11-15 b1: created from Reflexion, partial overlap with small-always-loaded-layer
