---
name: Inline the memory file whole up to a budget, then head and tail
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Inline an agent's memory state file whole up to 96 KiB; beyond that keep the first 64 KiB and last 16 KiB, with a marker naming the omitted bytes and the file path.

## Sources
- sources/repos/Bande-a-Bonnot__Boucle-framework.md: src/runner/context.rs; the marker also tells the agent to move archival history out of the hot file

## History
- 2026-11-17 b89: created from the Boucle repo note
