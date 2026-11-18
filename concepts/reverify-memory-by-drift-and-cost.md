---
name: Re-check a remembered fact when drift is likely and checking is cheap
aliases: [verify memory before answering, say an answer is memory-derived]
kind: process
parent: memory-fit-for-use
io: {input: a remembered fact an answer needs, operation: weigh its drift risk against the cost of checking it live, output: a checked fact or an answer marked as memory-derived and possibly stale}
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations: []
status: dropped
demoted_to: reverify-memory-by-drift-and-cost
---
Applied to reading memory: re-check a remembered fact before using it when it is likely to drift and cheap to verify. When checking is costly, an interactive turn may answer from memory, saying so and that it may be stale.

## Implementations
- sources/repos/openai__openai-agents-python.md: one agent SDK's memory read prompt verifies drift-prone cheap facts before answering, and otherwise labels the answer memory-derived and offers a live refresh (unmeasured)
- sources/repos/openai__codex.md: the memory read-path prompt gives the same rule: verify drift-prone facts that are cheap to check, otherwise answer in an interactive turn saying the answer is memory-derived and may be stale (unmeasured)
- sources/repos/nanocoai__nanoclaw.md: the agent's editable memory-behaviour file says to re-read specific facts (dates, numbers, identifiers) before answering from memory, even when it thinks it remembers (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study; memory-fit-for-use says a memory must be current but not how a reader decides when to check, so this is a child
- 2026-11-18 b147: age-note-on-recalled-memory (technique) attached from the OpenDev repo study; statement unchanged
- 2026-11-18 f-b146: statement restores the source's condition that answering from unchecked memory is for an interactive turn (verifier b146, log 19642)
- 2026-11-18 f-b146: Implementations line from the codex repo study, whose read_path.md states the rule; it sat only as a gloss on memory-summary-then-capped-search (verifier b146, log 19629 and missed)
- 2026-11-18 f-b143: Implementations line from the nanoclaw repo study, item 15's re-read rule (verifier b143, missed)
- 2026-11-18 c: demoted to technique reverify-memory-by-drift-and-cost on memory-fit-for-use: 'Re-check a remembered fact before using it when it is likely to drift and cheap to verify' is how to test the 'current' condition in 'a stored memory is valid for a query only if it is current, true and applies'.
