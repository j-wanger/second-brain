---
name: A Markdown memory runtime scored 52.9% on bounded LongMemEval-S against 5.8% with no memory
status: dropped
kind: finding
attached_to:
  - {to: memory-index-retrieve-read, as: evidence+}
---
On LongMemEval-S bounded to 12 sessions per episode (120 episodes, Haiku 4.5 host, Sonnet judge), a Markdown memory runtime scored 52.9% against 35.8% for a competitor and 5.8% with no memory.

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: README claim; raw experiments not in the clone, so unverified; LLM judge; no split of read and write parts

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory
- 2026-11-16 f-b61: moved from memory-can-raise-task-outcomes to memory-index-retrieve-read (verifier b61, log 9372): LongMemEval-S is conversational recall QA, so it does not show gains in task outcomes beyond recall; kept as an unverified whole-system recall result
- 2026-11-17 f-fix-b63: dropped as evidence (verifier fix-b63, log 10352): a whole-system recall score, unattributed to any part, supports nothing about the decomposition memory-index-retrieve-read states; recorded instead as an unverified Implementations line there
