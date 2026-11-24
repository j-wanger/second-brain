---
id: agent-memory/3
theme: agent-memory
question: Who may write, and where the store lives
status: proposed
ideas:
- memory-store-outlives-the-harness
- share-memory-as-widely-as-users-expect
- write-provenance-gate
---
**Default:** Record each entry's origin. Accept writes only from trusted sources, such as the owner or graded outcomes; keep untrusted text out of compaction summaries; rank untrusted entries lower at retrieval [[write-provenance-gate]]. Keep the store in plain files with a rebuildable index that no single harness owns [[memory-store-outlives-the-harness]], shared as widely as users expect it to carry, each session keeping its own workspace [[share-memory-as-widely-as-users-expect]] (unmeasured; the sharing scope is open). Agent boundaries owns what may change the agent's own steering.
**Why:** A poisoned write to reloaded state acts later, away from the moment that caused it [[agent-writable-state-is-attack-surface]]. A false approval in a self-written summary drove a successor's unauthorized actions [[false-approval-in-summary-drove-actions]].
**Changes when:** Trust labels are shown when entries are read: in one test, quarantining flagged writes then added nothing measurable, while removing the labels raised attack success [[trust-labels-outweighed-quarantine]]. Keep the labels in every case; whether they can stand in for the trusted-write rule is open, and until then the rule stays.

## History
- 2026-11-23: extracted verbatim from themes/agent-memory.md section 3; ideas placed by the principles dry run (review/principles/)
