---
id: agent-memory/4
theme: agent-memory
question: What form to store it in
status: proposed
ideas:
- append-only-memory
- bound-durable-records
- derive-from-raw-not-prior-summaries
- derived-knowledge-checkable-against-origin
- incremental-index-work-bounded-by-new-content
- raw-value-summary-key
---
**Default:** The raw record is the authority. Anything derived points back to its origin and never replaces it [[derived-knowledge-checkable-against-origin]]. Retrieval returns raw text; summaries and extracted facts serve only as extra keys [[raw-value-summary-key]]. New notes are built from raw records, not earlier summaries [[derive-from-raw-not-prior-summaries]]. Change the store by appending: link new facts to old ones and mark old entries invalid or remove them whole, never editing in place [[append-only-memory]]. Run records keep pointers and bounded excerpts, not repeated snapshots [[bound-durable-records]]; an index over growing history updates from new content and a bounded tail [[incremental-index-work-bounded-by-new-content]] (unmeasured).
**Why:** Summaries lose information and summaries of summaries compound errors. Agents searching a raw history file outscored memory stores on one long conversation [[agents-on-raw-history-beat-memory-stores]]; a lean compaction plus one search into the archive recalled more than a larger summary [[compaction-recovery-beat-larger-summary]]. Repeated consolidation lost tasks a model had already solved [[consolidation-lost-solved-tasks]].
**Changes when:** The domain favours distilled form: experiential memory beat raw history on one benchmark, and its authors conclude the effect depends on the domain [[experiential-memory-beat-raw-on-tau2]]. Even then, keep the raw record as source and test the distilled form against it.

## History
- 2026-11-23: extracted verbatim from themes/agent-memory.md section 4; ideas placed by the principles dry run (review/principles/)
