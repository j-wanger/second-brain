---
name: A worker gets its assignment inline and the parent transcript as a file
kind: technique
attached_to:
  - {to: share-full-traces-between-agents, as: technique}
---
Give a memory worker its assignment inline and the parent transcript, minus reasoning and system messages, only as a read-only file to search for a missing fact, framed as evidence, not tasks; delete the file when the worker ends.

## Sources
- sources/repos/letta-ai__letta-code.md: src/agent/subagents/memory-handoff.ts (unmeasured)

## History
- 2026-11-18 b138: created from the Letta Code repo study; the full trace is passed, but on demand rather than inline
