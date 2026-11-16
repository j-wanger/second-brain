---
name: Snapshot-per-compaction and raw tool output bloated session logs
kind: finding
attached_to:
  - {to: bound-durable-records, as: evidence+}
---
One agent session log reached 732 MB: 337.8 MB in 684 compaction records, each copying retained history, and 230.8 MB of raw tool output. In another, repeated inline images were 10.66 of 11.36 GiB, about 213x their unique size.

## Sources
- notes/items/gh-openai-codex-issues-24948.md: issue reproductions with byte counts and no payloads; one tool, reporter measurements

## History
- 2026-11-16 b38: created from the Codex session-log growth issue
