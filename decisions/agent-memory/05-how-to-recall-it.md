---
id: agent-memory/5
theme: agent-memory
question: How to recall it
status: proposed
ideas:
- agent-search-over-memory-backend
- hybrid-retrieval
- memory-timing-schedule
- retrieve-by-current-step
---
**Default:** Choose the recall schedule on its own [[memory-timing-schedule]]. Start with task recall at start plus search on the agent's request: in one test an always-on block mostly restated itself at much higher cost [[always-on-memory-restated]]. Rank by several signals at once (keyword, embedding, shared entities) [[hybrid-retrieval]]; fusing two rankers raised recall [[fused-semantic-and-structural-ranks]]. Let the agent write its own queries and search until it can answer, and compare any backend with plain search by the same agent [[agent-search-over-memory-backend]].
**Why:** Each signal misses what the others catch. Agent search beat one-shot retrieval over the same store [[agentic-card-search-beat-one-shot-rag]].
**Changes when:** Constraints must hold over a long run: re-delivering them at checkpoints helped some models [[restatement-and-monitor-barely-help]]. Raw text is indexed and latency counts: keyword-only search then matched embeddings at a fraction of the latency [[keyword-matched-embeddings-once-raw-indexed]].

## History
- 2026-11-23: extracted verbatim from themes/agent-memory.md section 5; ideas placed by the principles dry run (review/principles/)
