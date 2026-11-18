---
name: Save a memory at once and hint at the closest existing one
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
On a memory save, store it immediately, search for similar memories, and return a hint naming the closest so the agent's own model decides whether to merge; near-duplicates above 92% similarity are removed in the background.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: proxy/memory_handler.py and wiki/memory.md; the 92% rule is from the docs; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-17 f-b130: moved from memory-index-retrieve-read to its new child idea dedupe-memory-at-write (verifier b130, log 18007)
