---
name: Readers that load whole session logs hit 17 GB of memory
kind: finding
attached_to:
  - {to: bound-durable-records, as: evidence+}
---
Session readers that load whole log files hit 17 GB RSS on bloated logs; a record reader should read the tail.

## Sources
- notes/items/gh-openai-codex-issues-24948.md: reported in the issue thread; one tool

## History
- 2026-11-16 b38: created from the Codex session-log growth issue
