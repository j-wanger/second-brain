---
name: Store one file per session with its timestamp in the file name
kind: technique
attached_to:
  - {to: memory-fit-for-use, as: technique}
---
Store memory as one file per conversation session with the session timestamp in the file name, so the agent can turn relative dates into absolute ones and prefer the most recent memory without a metadata store.

## Sources
- notes/items/letta-com-blog-benchmarking-ai-agent-memory.md: _chunk_by_session_with_timestamp, paired with prompt rules on dates and conflicts

## History
- 2026-11-16 b61: created from Letta's LoCoMo benchmarking post
