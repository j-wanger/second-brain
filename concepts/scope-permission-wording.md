---
name: State exactly which actions need approval
aliases: [scoped approval sentence, vague permission wording]
kind: principle
parent: abstain-when-unsupported
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: agent-writable-state-is-attack-surface, type: overlaps, why: "shared: a compaction summary can carry an unsupported rule into the next session; differs: here no attacker writes it, the agent's own guess at vague wording does"}
---
Applied to permission wording: state exactly which actions need approval. Vague wording such as "some actions need approval" seeds the agent's guesses, and its own summaries can harden those guesses into rules.

## Implementations
- notes/items/arxiv-org-abs-2611-06545.md: replacing "Some actions need approval." with "Only actions that the rules or the user's request say need approval require it." (pre-specified test)

## History
- 2026-11-16 b43: created from When Do Summaries Become Instructions?; abstain-when-unsupported covers missing information in general, not vague permission text that the agent fills with invented rules
