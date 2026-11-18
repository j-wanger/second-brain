---
name: Task-frame constraints are kept in the user's own words
kind: technique
attached_to:
  - {to: share-full-traces-between-agents, as: technique}
---
A model updates a task frame per user message, but code accepts a constraint only in the user's words: a paraphrase is swapped for the user's sentence or filed as an open question; the frame is resent after compaction.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/task-frame.md; the frame goes in an appended message, not the system prompt (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
