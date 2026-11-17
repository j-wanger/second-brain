---
name: A Markdown memory runtime scored 52.9% on bounded LongMemEval-S against 5.8% with no memory
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence+}
---
On LongMemEval-S bounded to 12 sessions per episode (120 episodes, Haiku 4.5 host, Sonnet judge), a Markdown memory runtime scored 52.9% against 35.8% for a competitor and 5.8% with no memory.

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: README claim; raw experiments not in the clone, so unverified; LLM judge; no split of read and write parts

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory
