---
name: A missing fact loses value as the agent commits to actions
aliases: [clarification timing, commitment model, late information can hurt]
kind: principle
parent: ask-before-acting-when-ambiguous
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: memory-timing-schedule, type: borrows_from, why: "when information reaches the agent is a schedule choice; here the right schedule depends on the kind of fact"}
---
Applied to when a missing fact arrives: its value falls as the agent commits actions that depend on it. Goal facts lose value fast, input facts slowly, and a late fact can do worse than none.

## Implementations
- notes/items/arxiv-org-abs-2605-07937.md: give goal-like context (intent, what done means) at the start; input-like context (file locations, example data) can wait for a request (the note's inference)

## History
- 2026-11-16 b63: created from the clarification-timing paper, as a child of ask-before-acting-when-ambiguous (adds why the question must come before acting, and how fast each kind of fact loses value)
