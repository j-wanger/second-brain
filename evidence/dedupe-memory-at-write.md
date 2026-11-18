---
name: "Catch memory duplicates when a memory is written, and let the agent decide the merge"
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
Check for a near-duplicate when a memory is saved, and hand the merge decision to the agent's own model with the closest match named, instead of a separate model.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: memory_save stores at once and returns a hint naming the closest existing memory; the user's own model decides whether to merge (unmeasured)
- sources/repos/langchain-ai__langmem.md: optional extra phases re-run a separate memory-manager call over retrieved plus new memories, without the conversation by default, to deduplicate before writing back (the contrasted practice, unmeasured)

## History
- 2026-11-18 c: demoted from idea dedupe-memory-at-write: 'Applied to consolidation: check for a near-duplicate when a memory is saved, and hand the merge decision to the agent's own model' is a specific way to run memory-index-retrieve-read's 'evolve (consolidate...)' operation.
