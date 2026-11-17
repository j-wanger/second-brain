---
name: Keep fact-gathering blind to the goal it serves
aliases: [task blinding, objective research]
kind: pattern
parent: independent-verifier
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: checker-sees-intent-not-code, type: borrows_from, why: "both withhold what would bend a judgment; there the code is hidden from the test writer, here the task is hidden from the researcher"}
---
Applied to gathering facts for a task: keep the agent that gathers them from seeing what the task wants to build, so its findings describe what is, not what the task hopes is true.

## Implementations
- notes/items/gh-humanlayer-humanlayer.md: HumanLayer's researcher reads only descriptive questions written from the ticket and is forbidden to read the ticket itself (unmeasured)

## History
- 2026-11-16 f-b57: created (verifier b57, log 8704) as a child of independent-verifier: the b57 store_gap said no idea states that fact-gathering should be blind to the goal it serves, which makes the outcome new, not an attach to review-checks-correctness-not-need
