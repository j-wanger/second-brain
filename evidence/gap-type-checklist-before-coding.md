---
name: Have the agent state, per gap type, what the intent leaves open
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
Give the agent a fixed list of gap types (such as units, ordering, tie rules, collection semantics) and have it state, for each, what the intent fixes and what it leaves open, then ask about or test the open points.

## Sources
- notes/items/arxiv-org-abs-2607-00711.md: the note's proposal from the ten-type taxonomy (unmeasured)

## History
- 2026-11-16 b56: created from ClarifyCodeBench
