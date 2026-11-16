---
name: Trigger memory review by counters, not judgment
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Trigger memory review every 10 user turns and skill review every 10 tool iterations, counted by code after each turn and reset when fired, rather than letting the model decide when to review.

## Sources
- notes/items/gh-nousresearch-hermes-agent.md: Hermes Agent turn finalizer (unmeasured)

## History
- 2026-11-16 b31: created from Hermes Agent
