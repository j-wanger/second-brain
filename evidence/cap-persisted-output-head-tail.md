---
name: Cap persisted tool output at a size, keeping head and tail
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Cap tool and MCP output persisted in a durable record at 64 KiB, keeping head and tail with a truncation marker in the middle.

## Sources
- notes/items/gh-openai-codex-issues-24948.md: PERSISTED_COMMAND_OUTPUT_MAX_BYTES and truncate_middle_with_marker in the Codex clone

## History
- 2026-11-16 b38: created from the Codex session-log growth issue
