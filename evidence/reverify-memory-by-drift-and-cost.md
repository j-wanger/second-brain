---
name: "Re-check a remembered fact when drift is likely and checking is cheap"
kind: technique
attached_to:
  - {to: memory-fit-for-use, as: technique}
---
Re-check a remembered fact before using it when it is likely to drift and cheap to verify. When checking is costly, an interactive turn may answer from memory, saying so and that it may be stale.

## Sources
- sources/repos/openai__openai-agents-python.md: one agent SDK's memory read prompt verifies drift-prone cheap facts before answering, and otherwise labels the answer memory-derived and offers a live refresh (unmeasured)
- sources/repos/openai__codex.md: the memory read-path prompt gives the same rule: verify drift-prone facts that are cheap to check, otherwise answer in an interactive turn saying the answer is memory-derived and may be stale (unmeasured)
- sources/repos/nanocoai__nanoclaw.md: the agent's editable memory-behaviour file says to re-read specific facts (dates, numbers, identifiers) before answering from memory, even when it thinks it remembers (unmeasured)

## History
- 2026-11-18 c: demoted from idea reverify-memory-by-drift-and-cost: 'Re-check a remembered fact before using it when it is likely to drift and cheap to verify' is how to test the 'current' condition in 'a stored memory is valid for a query only if it is current, true and applies'.
