---
name: Memory injected at session start with no query was off-topic all session
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
Composing proactive memory injection when a session started, before any user turn, ran retrieval on an empty query and injected the most recently updated memories, frozen for the whole session; a user saw them off-topic.

## Sources
- sources/repos/eous__turnstone-memory.md: observed live, no measurement; the fix composes after the first user turn, then freezes

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
