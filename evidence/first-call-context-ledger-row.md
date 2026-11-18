---
name: Record first-call context per trial, cache tokens included
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
For each trial write one ledger row recording first-call context (uncached input plus cache write plus cache read), token kinds, turns and wall time, so the cost of always-loaded context is visible per run.

## Sources
- notes/items/harnesstax-github-io.md: harnesstax-replication scripts/first_call.py
- notes/items/gh-promtengineer-context-rot-lab.md: logs first-prompt tokens, total prompt tokens and cache rate per run, to show what each context element costs
- notes/items/gh-mdalexandre-claude-code-lean-agents.md: measure_subagents.py sums uncached, cache-write and cache-read input on each subagent's first request, dedupes streamed copies by request id, prints median and p90 per agent type
- sources/repos/github__gh-aw.md: ADR 27137 and token_usage_parse.go take the input plus cache-read tokens of a run's first model call as the size of ambient context; read, not run
- sources/repos/rbartoli__harnesstax-replication.md: scripts/first_call.py; first_call_ctx = uncached + cache-write + cache-read of the first model call, with turns and wall time per trial

## History
- 2026-11-16 b32: created from HarnessTax
- 2026-11-16 b60: Sources line from context-rot-lab; statement unchanged
- 2026-11-17 f-b74: verifier b74 (log 11316): the gh-mdalexandre-claude-code-lean-agents line written as a bare line after History moved into ## Sources, stray heading text removed; statement unchanged
- 2026-11-17 f-b128: Sources line from the gh-aw repo study, merged from first-call-tokens-measure-ambient-context (verifier b128, log 17746); statement unchanged
- 2026-11-18 b151: Sources line from the harnesstax-replication repo study; statement unchanged
