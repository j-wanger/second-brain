---
name: Middleware repairs tool names, refuses repeats and reverts failed fixes
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Put middleware between agent and tools: fuzzy-match tool names, reject exact repeat commands, and have the fix tool run the tests and revert on failure.

## Sources
- notes/items/arxiv-org-abs-2403-17134.md: Section III-E; detect_command_repetition; write_fix

## History
- 2026-11-16 b58: created from RepairAgent (ICSE 2025)
