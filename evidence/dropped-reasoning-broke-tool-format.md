---
name: Dropping earlier reasoning from the history broke one model's tool calls
kind: finding
attached_to:
  - {to: share-full-traces-between-agents, as: evidence+}
---
When earlier reasoning was dropped from multi-turn tool history, gpt-oss-20b ended 8 of 30 runs in server errors, and 17 of the other 22 emitted tool names with format tokens; none did on the first turn (0/22).

## Sources
- sources/repos/Chuw1__handoff-audit.md: one 30-run screen on vLLM; fixed by sending reasoning back between turns

## History
- 2026-11-17 b90: created from the handoff-audit repo
