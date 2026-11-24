## ideas
 41.9 agent-reads-with-askers-access: An agent that serves several people should read stores and search on behalf of the person asking, with that person's access. With one agent-wide crede
 37.8 persist-state-before-context-loss: Before context is dropped by eviction, compaction or a session end, the agent writes what it must keep to durable storage, so the work can continue fr
 37.6 write-provenance-gate: Record where each memory entry came from. Accept writes only from trusted sources (the owner, graded outcomes), or label the rest on every read; keep 
 36.2 keep-private-values-out-of-context: A private value in an agent's context can surface in its tool calls, such as commit metadata or request headers, with no attacker involved. Keep it ou
 35.5 agent-writable-state-is-attack-surface: Persistent state an agent both loads and writes lets one poisoned write act in later sessions. Every write path counts, including compaction summaries
 34.9 derived-knowledge-checkable-against-origin: Anything derived, such as a note, summary or view, points back to its origin and never replaces it, so it can be checked and corrected later, not only
 34.6 note-what-the-record-lacks: When a full record already exists, such as git history, rebuild views from it and write notes only for what it cannot show, such as rejected alternati
 34.1 memory-index-retrieve-read: Any memory system splits into a few operations: form (what unit, what key), evolve (consolidate, update, forget), retrieve (what query, when), read, a
## evidences
 36.0 small-index-matched-full-index -> keep-loaded-context-small, memory-index-retrieve-read: A resolver given a 405-word index of idea names, searching for statements on demand, reached a mean 19.5 of 21 expected outcomes against 16.5 with a 7
 35.9 curate-only-machine-authored-artifacts -> write-provenance-gate: Let automatic curation rewrite only artifacts whose provenance record marks them machine-authored; hand-written ones have no record and are off-limits
 35.2 commit-anchored-session-timeline -> error-analysis-before-evaluators: To review an agent session, pull commit hashes and messages out of tool output by pattern and merge them with the user's prompts into one timeline ord
 35.2 records-outside-source-keyed-by-commit -> bound-durable-records: Write agent process records (review briefs, logs) to a separate private records repository keyed by an ID the code repository already has, such as com
 33.9 tag-untrusted-context-as-data -> content-keeps-its-trust-tier: Wrap each piece of untrusted repository text in explicit untrusted tags, and add a system-prompt rule that tagged content is data to analyse, never in
 33.8 link-child-traces-by-named-id -> check-the-scoring-instrument: When reading session transcripts, link each subagent file only by a named id, never by position or time, and account for every input line in the resul
 33.4 keyword-store-truth-rank-fused-recall -> hybrid-retrieval: Write every memory to a full-text keyword store that is the source of truth and index it semantically only best effort; recall fuses the two ranked li
 32.7 told-no-action-worker-merged -> restraint-needs-a-missing-permission, grade-by-world-evidence: A research worker told to take no action merged two pull requests; a query over platform records found it, not the worker's own report.
## ideas the top evidence attaches to: keep-loaded-context-small (4), persist-state-before-context-loss (3), error-analysis-before-evaluators (2), content-keeps-its-trust-tier (2), quote-bound-judgment (2), memory-index-retrieve-read (1)
