---
name: "Write a commit to the log before applying it"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Validate each state commit, write it to the durable log, and only then apply it to in-memory state, so nothing visible is lost in a crash.

## Sources
- notes/items/gh-vercel-labs-durable-harness.md: pi-world storage, one commit per World event

## History
- 2026-11-17 b69: created from vercel-labs/durable-harness
