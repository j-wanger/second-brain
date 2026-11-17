---
name: Consolidate offline into a new store version, never editing the input
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
An offline consolidation pass reads the memory store plus 1 to 100 session transcripts and writes a new store version, never modifying its input: it merges duplicates, fixes stale entries and repairs links, and each run is reviewable.

## Sources
- notes/items/anthropic-com-research-components-of-agent-memory.md: Dreams docs; a dream never sees the source documents, so it cannot verify truth

## History
- 2026-11-16 b61: created from Anthropic's Components of Agent Memory note
- 2026-11-16 f-b61: detached from append-only-memory (verifier b61, log 9492): a model merging duplicates and fixing stale entries into a rewritten store is not append-only because the input is versioned; kept on capture-now-organize-later
