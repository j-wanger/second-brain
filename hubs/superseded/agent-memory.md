---
type: problem
name: agent-memory
aliases: []
---
How an agent keeps, finds and corrects what it learned across sessions.

## Concepts
- capture-now-organize-later: Capture now, organize later
- knowledge-moves-between-layers: Knowledge moves between layers, both ways
- derived-knowledge-checkable-against-origin: Derived knowledge must be checkable against its origin
- note-is-a-bet: A note is a bet on future usefulness
- small-always-loaded-layer: Keep the always-loaded layer small
- bounded-recent-memory: Keep only the latest lessons in working memory
- deterministic-memory-validator: Check memory rules with code, not a model
- stateless-subagents: Subagents start without memory
- induce-routines-from-successes: Distill reusable lessons from successful runs
- abstract-over-concrete-memory: Abstract memory transfers, concrete memory misleads
- deterministic-baseline-first: Deterministic first: code before model judgment
- raw-value-summary-key: Store raw text; use summaries only to find it
- note-per-item-before-answer: Take a note on each retrieved item before answering
- abstain-when-unsupported: Say it is missing instead of inventing it
- memory-index-retrieve-read: Memory is index, retrieve, read
- append-only-memory: Memory adds and retires entries; it never rewrites them
- hybrid-retrieval: Combine keyword, semantic and entity search
- memory-trades-accuracy-for-cost: Retrieved memory trades accuracy for cost
- experience-copying: Agents follow what memory tells them, errors included
- drop-stale-before-exposure: Remove superseded facts before the agent sees them
- note-what-the-record-lacks: Note only what the primary record cannot show
- memory-timing-schedule: When memory is used is a design choice of its own
- keep-loaded-context-small: Keep what is loaded every turn small
- agent-writable-state-is-attack-surface: Agent-writable persistent state is an attack surface
- plan-as-retrieval-query: Query memory with the agent's plan, not the task text
- propagate-invalidation: A change can make dependent facts stale too
- derive-from-raw-not-prior-summaries: Build each summary from raw records, not earlier summaries
- memory-fit-for-use: When memories disagree, pick the one fit for the query
- gate-writes-by-expected-lifespan: Decide at write time whether something is worth storing
- retention-over-lifespan: Check each fact stays stored for as long as it is needed
- write-provenance-gate: Tag every memory write with its source and gate on it
- enforce-advice-at-action-points: Advice must be checked where it applies, not just held in context
- memory-on-retry: Use memory only after a memory-free attempt fails
- selective-repair: A memory repair must remove the bad and keep the good
