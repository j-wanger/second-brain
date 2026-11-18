---
name: Re-check a remembered fact when drift is likely and checking is cheap
aliases: [verify memory before answering, say an answer is memory-derived]
kind: process
parent: memory-fit-for-use
io: {input: a remembered fact an answer needs, operation: weigh its drift risk against the cost of checking it live, output: a checked fact or an answer marked as memory-derived and possibly stale}
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations: []
---
Applied to reading memory: re-check a remembered fact before using it when it is likely to drift and cheap to verify. When checking is costly, answer from memory but say so and that it may be stale.

## Implementations
- sources/repos/openai__openai-agents-python.md: one agent SDK's memory read prompt verifies drift-prone cheap facts before answering, and otherwise labels the answer memory-derived and offers a live refresh (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study; memory-fit-for-use says a memory must be current but not how a reader decides when to check, so this is a child
- 2026-11-18 b147: age-note-on-recalled-memory (technique) attached from the OpenDev repo study; statement unchanged
