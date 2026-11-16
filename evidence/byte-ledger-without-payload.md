---
name: Ledger record counts and bytes per run, with no payload
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Keep a per-run aggregate of record type, count and bytes, with no payload, so record growth can be diagnosed without storing or leaking content.

## Sources
- notes/items/gh-openai-codex-issues-24948.md: what the issue reporters posted in place of their logs

## History
- 2026-11-16 b38: created from the Codex session-log growth issue
