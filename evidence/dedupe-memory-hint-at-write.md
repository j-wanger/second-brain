---
name: Save a memory at once and hint at the closest existing one
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
On a memory save, store it immediately, search for similar memories, and return a hint naming the closest so the agent's own model decides whether to merge; similarity alone never deletes a memory.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: proxy/memory_handler.py and wiki/memory.md; the 92% rule is from the docs; unmeasured
- sources/repos/headroomlabs-ai__headroom.md: 2026-11-23: the repo later dropped the documented background deletion above 92% similarity, since related memories can describe distinct facts; replacing one now needs an explicit update (the case to avoid)

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-17 f-b130: moved from memory-index-retrieve-read to its new child idea dedupe-memory-at-write (verifier b130, log 18007)
- 2026-11-23 b180: dated line added and statement reworded: headroom later dropped the background deletion of similar memories (removal lens, note item 38); the 92% rule came from note item 26
