---
name: Catch memory duplicates when a memory is written, and let the agent decide the merge
aliases: [write-time dedup, merge hint]
kind: pattern
parent: memory-index-retrieve-read
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations: []
status: dropped
demoted_to: dedupe-memory-at-write
---
Applied to consolidation: check for a near-duplicate when a memory is saved, and hand the merge decision to the agent's own model with the closest match named, instead of a separate model.

## Implementations
- sources/repos/headroomlabs-ai__headroom.md: memory_save stores at once and returns a hint naming the closest existing memory; the user's own model decides whether to merge (unmeasured)
- sources/repos/langchain-ai__langmem.md: optional extra phases re-run a separate memory-manager call over retrieved plus new memories, without the conversation by default, to deduplicate before writing back (the contrasted practice, unmeasured)

## History
- 2026-11-17 f-b130: created as a child of memory-index-retrieve-read (verifier b130, log 18007): the log's store_gap said no idea covers when and by whom memory duplicates are merged; dedupe-memory-hint-at-write moved here
- 2026-11-18 b137: refined with the langmem repo study; statement unchanged
- 2026-11-18 f-fix-b131: 'or a later pass' removed from the statement; the only source also runs a background pass that removes near-duplicates (verifier fix-b131, log 18558)
- 2026-11-18 c: demoted to technique dedupe-memory-at-write on memory-index-retrieve-read: 'Applied to consolidation: check for a near-duplicate when a memory is saved, and hand the merge decision to the agent's own model' is a specific way to run memory-index-retrieve-read's 'evolve (consolidate...)' operation.
