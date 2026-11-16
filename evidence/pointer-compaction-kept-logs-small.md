---
name: Pointer-based compaction kept session files small
kind: finding
attached_to:
  - {to: bound-durable-records, as: evidence+}
---
With pointer-based compaction, 3,233 local session files totalled 1.79 GB (median 331 KB, p95 1.4 MB, largest 55.2 MB). In the largest, tool results were 96% of bytes and compaction entries under 0.1 MB.

## Sources
- notes/items/gh-openai-codex-issues-24948.md: measured on one user's local sessions of one harness

## History
- 2026-11-16 b38: created from the Codex session-log growth issue
