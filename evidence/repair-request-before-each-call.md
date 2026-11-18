---
name: Repair the request before every model call
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before each model call, strip malformed tool calls, drop orphan tool results, backfill missing ones and cap tool-result size, measuring pressure from provider usage when it matches the request and an estimate otherwise.

## Sources
- notes/items/gh-hkuds-nanobot.md: context_governance.py; unmeasured
- sources/repos/HKUDS__nanobot.md: runner.py drops tool calls with a missing or non-string name before execution and saving, retries once with a note, then falls back to a no-tools request; context_governance.py backfills missing results
- sources/repos/langchain-ai__deepagents.md: patch_tool_calls.py handles tool calls left with no result before each agent run; shows the backfill step only; unmeasured

## History
- 2026-11-16 b60: created from the nanobot repo study
- 2026-11-17 b94: Sources line from the nanobot repo note
- 2026-11-18 b137: Sources line from the deepagents repo study
