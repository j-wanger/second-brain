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
- 2026-11-18 b157: Sources line from the RepairAgent repo study; statement unchanged
- 2026-11-18 f-b157: verifier b157 (log 20872): RepairAgent repo line removed: the RepairAgent paper note already cites detect_command_repetition from the same system; a paper and its own repo are one source; statement unchanged
