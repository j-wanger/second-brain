---
name: A compaction entry stores a summary and a pointer, not a copy
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Store a compaction as a summary plus a pointer to the first kept entry, not a copy of the retained history, and schedule no internal retry when a recovery compaction fails.

## Sources
- notes/items/gh-openai-codex-issues-24948.md: pi's CompactionEntry with firstKeptEntryId, described as the contrast

## History
- 2026-11-16 b38: created from the Codex session-log growth issue
