---
name: Middleware repairs tool names, refuses repeats and reverts failed fixes
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Put middleware between agent and tools: fuzzy-match tool names, reject exact repeat commands, and have the fix tool run the tests and revert on failure.

## Sources
- notes/items/arxiv-org-abs-2403-17134.md: Section III-E; detect_command_repetition; write_fix
- sources/repos/sola-st__RepairAgent.md: base.py; a repeated command is caught by verbatim match, then the agent is told to pick a totally different command or asked for three and the first non-repeat is taken (unmeasured)

## History
- 2026-11-16 b58: created from RepairAgent (ICSE 2025)
- 2026-11-18 b157: Sources line from the RepairAgent repo study; statement unchanged
