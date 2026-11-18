---
name: Inject only the capped memory index, and only when a fresh context window starts
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Inject only the memory index and memory-behaviour definition, each capped at 16k characters with a notice telling the agent to slim the file, only when a fresh context window starts, never on resume; deeper memory is read via links.

## Sources
- sources/repos/nanocoai__nanoclaw.md: memory/context.ts, session-hook.ts and docs/memory.md; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
