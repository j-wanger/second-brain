---
name: A shared contribution reward pays less for restating others' work
aliases: [echo discount, restatement reward]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations: []
---
Where many agents earn a shared reward for contributions, a contribution that restates the work it builds on must earn less, or agents are paid for repeating each other.

## Implementations
- sources/repos/tianzizhiming-svg__agentbridge.md: AITRAP's live reward code discounts echo nodes, commented as guarding against content restatement (unmeasured)

## History
- 2026-11-18 f-b159: created (verifier b159, log 21233): the b159 store_gap said no idea covers agents earning a live shared reward by restating others' work, and PROCESS resolves such a gap as new, not as an attach to close-easier-paths-to-the-goal (stated for eval environments); discount-echo-contributions re-attached here as its technique
