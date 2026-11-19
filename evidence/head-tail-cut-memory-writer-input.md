---
name: Cut long tool fields head and tail before the memory writer reads them
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Before a memory-writing model reads a tool call, cut each long tool field to 16,000 characters, keeping 60% head and 30% tail with an explicit elided marker between them.

## Sources
- notes/items/gh-thedotmack-claude-mem.md: claude-mem's observer prompt cuts tool fields this way and strips images
- sources/repos/thedotmack__claude-mem.md: src/sdk/prompts.ts; the observer is told not to infer the elided range, and images are stripped by content-block shape, not tool name

## History
- 2026-11-16 b61: created from claude-mem
- 2026-11-16 f-b61: moved from bound-durable-records to keep-loaded-context-small (verifier b61, log 9355): the cut bounds what the memory-writing model reads, not what a durable run record stores
- 2026-11-18 b159: Sources line from the claude-mem repo study; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): per-field cut of one memory-writer call's input
- 2026-11-19 f-b169: verifier b169 (log 22639): moved from assemble-one-shot-prompt-by-part to reduce-bulky-input-before-the-model-reads-it (technique): head and tail reduction of bulky tool fields before a model reads them
