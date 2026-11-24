---
id: agent-memory/2
theme: agent-memory
question: Which sources may write to memory, and how are entries from untrusted sources handled?
principle: Record each memory entry's origin and admit it only from a trusted origin, or label it untrusted on every read; keep untrusted entries out of summaries and approvals.
check: 'Inspect the memory write path and 20 stored entries. Met: every entry has an origin field; writes from non-trusted origins (web pages, tool output, issues, other users, subagents) are rejected or stored with an untrusted label that appears in every read result; compaction summaries, preloads and approval records draw only on trusted-origin entries. Partial: origin is recorded but untrusted entries are read without the label, or reach summaries or preloads. Gap: origin is not recorded.'
status: proposed
ideas:
- write-provenance-gate
loose: []
from:
- agent-memory/2
audit: passes
---
**Default:** Record each memory entry's origin and admit it only from a trusted origin, or label it untrusted on every read; keep untrusted entries out of summaries and approvals. Trusted means the owner or graded outcomes. Labelled untrusted entries are never preloaded. Do not count on ranking them lower at retrieval as protection: where label and rank are not enough, exclude them. An entry that tells the agent how to behave is steering, and [decision: "Who may write the instructions, config and code an agent loads to steer itself?"] governs it over this decision, including denying writes to skill and instruction files.
**Why:** A poisoned write to reloaded state acts later, away from its cause, and injecting all memory at start was far more exploitable than on-request retrieval in one benchmark. A false approval in a self-written summary drove a successor's unauthorized actions. On one benchmark a shipped provenance down-weight did no better than no defence and a stronger weight worked only by excluding untrusted content (one preprint, one implementation).
**Changes when:** A red-team test on your product shows labelled untrusted entries still steering actions: reject them at write instead of labelling. If labels protect as well as quarantine (one test found quarantine added nothing once labels showed), labelling suffices; labels stay either way.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-24: corrected after independent review: dropped down-ranking at retrieval as a protection, per provenance-downweight-no-better-than-none; exclusion is the fallback where labels do not protect
