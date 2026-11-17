---
name: Re-read current state before each destructive write
aliases: [cancel only what was replaced]
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
  - {to: retry-only-on-the-cause, as: technique}
---
Cancel only work something replaced: re-read the current state, the replacement and the candidate before each write, act only on runs created before the pruning run, and treat a missing or invalid opt-in as keep.

## Sources
- notes/items/gh-bretfisher-agent-concurrency.md: the prune action re-reads stack, replacement and candidate attempt before each cancel
- sources/repos/BretFisher__agent-concurrency.md: src/prune.ts checks the top PR contains every lower head and rechecks stack and runs after collecting jobs, before the write

## History
- 2026-11-16 b8: created from agent-concurrency
- 2026-11-17 b90: Sources line from the agent-concurrency repo
