---
name: Assert no harness marker reaches the agent
aliases: [payload audit]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Assert in a test that no harness or tool marker appears in the agent's command, argv, working directory or prompt. When markers leaked and were renamed, earlier runs were declared not comparable.

## Sources
- notes/items/gh-intel-dokimi.md: dokimi's payload audit and its 2026-11-01 changelog entry

## History
- 2026-11-16 b8: created from dokimi
