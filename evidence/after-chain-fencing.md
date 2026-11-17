---
name: "Fence a shared journal by naming the last valid entry"
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
Each journal entry records the newest valid entry its writer saw; on replay an entry counts only if that matches, so a losing second writer's entries are ignored and it is told to stop. No lock service is needed.

## Sources
- notes/items/gh-vercel-labs-durable-harness.md: packages/pi-world/src/storage.ts, StorageFenced; not run

## History
- 2026-11-17 b69: created from vercel-labs/durable-harness
