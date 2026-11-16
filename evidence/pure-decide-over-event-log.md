---
name: A pure decide function over an append-only event log
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep an agent orchestrator's core as a pure function that returns facts; append the facts to a log and rebuild every view from it, so state survives crashes, duplicates and long waits.

## Sources
- notes/items/gh-kkkkhazix-agent-autoloop.md: kernel/decide.ts and kernel/store.ts (SQLite log, projections rebuilt)

## History
- 2026-11-16 b37: created from agent-autoloop
