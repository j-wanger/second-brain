---
name: Incremental indexing work scales with new content, not history
aliases: [bounded incremental indexing, do not re-embed the prefix]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: raw-value-summary-key, type: supports, why: "indexing raw history stays affordable as it grows only if each update redoes just the new part"}
---
When an index over a growing history is updated as content arrives, make each update's work depend on the new content and a bounded tail, not on reprocessing the whole prefix.

## Implementations
- sources/repos/Litmeb__RAW-RAG.md: source of the freeze-full-chunks-reembed-tail technique; no separate instance
- sources/repos/zilliztech__claude-context.md: a Merkle DAG of file hashes limits re-indexing to added, removed or modified files, and an embedding failure aborts the run rather than leave a silently partial index (unmeasured)

## History
- 2026-11-17 f-b98: created (verifier b98, log 14205): no idea covered keeping incremental indexing work bounded by new content, so the technique could not attach to raw-value-summary-key (return raw text, not summaries); placed under wasted-model-calls, the closest hub
- 2026-11-17 b120: content-addressed-branch-tagged-index (technique) attached from the Continue repo study; statement unchanged
- 2026-11-18 b165: Implementations line from the claude-context repo study; statement unchanged
