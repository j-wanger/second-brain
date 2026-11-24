---
id: agent-memory/4
theme: agent-memory
question: What form is memory kept in, and what is the authority?
principle: 'Keep the raw record as the authority: retrieval returns raw text, and every summary or extracted fact links back to its source and never replaces it.'
check: 'Run 5 retrieval queries and open 10 derived items (summaries, extracted facts, lessons), plus the consolidation job''s input. Met: retrieval returns raw source text or bounded raw excerpts with pointers and a cut marker; every derived item carries a link that resolves to a raw record still stored; consolidation reads raw records, not earlier summaries. Partial: links exist but retrieval returns only derived text, or consolidation reads prior summaries. Gap: raw records are discarded after summarizing, or derived items have no source link.'
status: proposed
ideas:
- derived-knowledge-checkable-against-origin
- raw-value-summary-key
- derive-from-raw-not-prior-summaries
- bound-durable-records
loose:
- incremental-index-work-bounded-by-new-content
- memory-store-outlives-the-harness
from:
- agent-memory/4
audit: passes
---
**Default:** Keep the raw record as the authority: retrieval returns raw text, and every summary or extracted fact links back to its source and never replaces it. Build new notes from raw records, not earlier summaries. A long memory hit is clipped to bounded raw excerpts with a pointer and an in-band marker for the rest, never swapped for a summary. For memory hits this outranks the reduction allowed by [decision: "How is tool and command output shaped before the model reads it?"], whose rules for keeping errors and marking cuts still apply.
**Why:** Summaries lose information and summaries of summaries compound errors: agents searching a raw history file outscored memory stores on one long conversation. A lean compaction plus one search into the raw archive recalled more than a larger summary.
**Changes when:** Your eval shows the domain favours distilled form (experiential memory beat raw history on one agentic benchmark; distilled lessons lifted a coding agent where raw trajectories barely moved): serve the distilled form, keeping the raw record as its source and testing the distilled form against it.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
