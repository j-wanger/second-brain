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
- 2026-11-19 b169: moved from keep-loaded-context-small to model-history-changed-only-where-content-enters (consolidation): the proposed idea keep-edited-history-a-valid-transcript failed admission part 2 (a narrower rule on how history the model saw may be changed, all unmeasured): technique on that idea, keeping a necessary history edit a valid record
- 2026-11-19 f-b169: verifier b169 (log 22574): restored to keep-loaded-context-small (technique): per-call history governance that caps stored tool results under measured context pressure; editing history after entry does not carry out model-history-changed-only-where-content-enters
