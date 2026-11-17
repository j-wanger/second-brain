---
name: "Observers read the journal and never write"
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
A viewer of a running session reads its journal and never writes, so by construction it cannot interfere with or fence the owning writer.

## Sources
- notes/items/gh-vercel-labs-durable-harness.md: pi-world/reader JournalReader; the note maps it to a seat watching a builder

## History
- 2026-11-17 b69: created from vercel-labs/durable-harness
