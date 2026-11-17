---
name: Cut long tool fields head and tail before the memory writer reads them
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Before a memory-writing model reads a tool call, cut each long tool field to 16,000 characters, keeping 60% head and 30% tail with an explicit elided marker between them.

## Sources
- notes/items/gh-thedotmack-claude-mem.md: claude-mem's observer prompt cuts tool fields this way and strips images

## History
- 2026-11-16 b61: created from claude-mem
