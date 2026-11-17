---
name: Reads never write memory; access is logged and settled later in batch
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
Reads never write the memory files: recalls and reads go to an access log, and memory weights are settled later in a batch, not at read time.

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: invariant 3 of the repo

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory
