---
name: Unbounded failed-compaction retries filled one log with 59.6 GB
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
  - {to: limits-outside-the-agent, as: evidence+}
  - {to: bound-durable-records, as: evidence+}
---
About 788 failed compaction retries, each appending a 72.75 MB snapshot, produced one 59.6 GB session file with no useful output; subagent fan-out produced 135 GB in two days.

## Sources
- notes/items/gh-openai-codex-issues-24948.md: issue reproductions; one tool

## History
- 2026-11-16 b38: created from the Codex session-log growth issue
