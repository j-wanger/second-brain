---
name: Tell the agent which failures predate its work
aliases: [pre-work test status]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations: []
---
An agent that starts without knowing whether the tests were already failing cannot tell its own breakage from pre-existing failures. Tell it the pre-work state before it changes anything.

## Implementations
- notes/items/gh-antoga-agents-contract.md: the author names an agent starting work without knowing whether the tests were already red as a problem to solve; the note infers the fix mostly keeps it from chasing pre-existing failures (unmeasured)

## History
- 2026-11-17 f-b73: created (verifier b73, log 11203): the b73 store_gap said no idea covers giving the agent the pre-work state, which makes the outcome new; baseline-test-status-at-start moved here from grade-by-world-evidence
