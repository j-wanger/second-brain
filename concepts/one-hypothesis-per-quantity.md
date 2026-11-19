---
name: Store each unknown quantity as its own hypothesis
aliases: [one hypothesis per quantity, split a rule into its quantities]
kind: pattern
parent: null
theme: agent-memory
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: propagate-invalidation, type: supports, why: "a verdict reaches only the quantity it tests when each quantity is stored apart; a combined rule falls whole"}
  - {to: memory-fit-for-use, type: overlaps, why: "shared: a stored claim holds only for its condition; differs: this sets how finely a learner stores what it does not yet know"}
---
When a learner records what it does not yet know, store one hypothesis per quantity, not a combined rule: "above threshold X, action A gives R" is three hypotheses, so a verdict on one leaves the other two standing.

## Implementations
- sources/repos/Infini-AI-Lab__hermit.md: the Hermit world-model learner stores the threshold's bracket, the action above it and the outcome above it as three files, not one rule (unmeasured)

## History
- 2026-11-17 f-b96: created (verifier b96, missed item 14): the Hermit core.md split had been folded into learned-context-states-facts-not-advice, which it does not illustrate; checked against memory-fit-for-use and propagate-invalidation, neither of which states it
