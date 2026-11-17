---
repo: mem0ai__mem0
url: https://github.com/mem0ai/mem0
commit: 753496cf1435d76c3a711f3af51303f7fdcb6420
studied: 2026-11-16
files_read: [README.md, docs/core-concepts/memory-evaluation.mdx, docs/core-concepts/how-it-works.mdx, docs/migration/oss-v2-to-v3.mdx, mem0/memory/main.py, mem0/utils/scoring.py, mem0/configs/prompts.py]
---
Mem0 is a memory layer for agents: conversation turns go in through `add`, an LLM distills them into stored facts with embeddings and entity links, and `search` returns ranked memories to put in the next prompt. The repo holds the open-source SDK; the benchmark numbers it reports are for the managed platform, measured with a separate open-sourced harness.

## Items

### 1. finding: The new algorithm scores 92.5 on LoCoMo (old 71.4), 94.4 on LongMemEval (old 67.8), 64.1 on BEAM 1M and 48.6 on BEAM 10M, at about 7K tokens per query with single-pass retrieval at top_200.
file: `README.md`
> | **LoCoMo** | 71.4 | **92.5** | 7.0K  | 0.88s  |
> | **LongMemEval** | 67.8 | **94.4** | 6.8K  | 1.09s  |
> | **BEAM (1M)** | — | **64.1** | 6.7K  | 1.00s  |
> | **BEAM (10M)** | — | **48.6** | 6.9K  | 1.05s  |
file: `README.md`
> All benchmarks run on the same production-representative model stack. Single-pass retrieval (one call, no agentic loops) at a top_200 retrieval budget. Scores reflect Mem0's managed platform, which includes proprietary optimizations not available in the open-source SDK; open-source users should expect directionally similar gains but not identical numbers.
file: `docs/core-concepts/memory-evaluation.mdx`
> All benchmarks run on the same production-representative model stack. Scores carry a ±1 point confidence interval due to judge inconsistency.
limits: managed platform, not the OSS SDK in this repo; model stack not named; ±1 point from judge inconsistency; vendor-run on its own harness; the old-vs-new comparison has no BEAM baseline.

### 2. finding: At 10M tokens BEAM drops hardest on temporal reasoning (61.8 to 16.3), event ordering (53.6 to 20.2) and multi-session reasoning (65.2 to 26.1), while preference and instruction following hold (88.3/90.4, 85.2/82.5).
file: `docs/core-concepts/memory-evaluation.mdx`
> | preference_following | 88.3 | 90.4 |
> | instruction_following | 85.2 | 82.5 |
file: `docs/core-concepts/memory-evaluation.mdx`
> | multi_session_reasoning | 65.2 | 26.1 |
file: `docs/core-concepts/memory-evaluation.mdx`
> | temporal_reasoning | 61.8 | 16.3 |
> | event_ordering | 53.6 | 20.2 |
file: `docs/core-concepts/memory-evaluation.mdx`
> Weaker categories at 10M (temporal reasoning, event ordering, multi-session reasoning) are open problems across the field.
limits: managed platform; 100 conversations per scale per the run commands; ±1 point judge noise; vendor-run.

### 3. finding: ADD-only memory pays on knowledge updates: on LongMemEval knowledge update scores 93.6 against 98.6 and 98.2 for single-session recall, because older similar facts still surface beside newer ones.
file: `docs/core-concepts/memory-evaluation.mdx`
> Temporal reasoning is the standout at a top_200 budget, reaching **97.0** on the temporal-reasoning category, with single-session user and assistant both near-saturated (98.6 and 98.2). Knowledge update (93.6) remains the hardest category for an additive, ADD-only architecture: older facts are preserved rather than overwritten, so semantically similar prior facts can still surface alongside newer ones.
limits: managed platform; LongMemEval 500 questions; ±1 point judge noise.

### 4. idea: Report memory-system accuracy together with context tokens per query and compare only at equal retrieval budget, model and latency; small benchmarks can be saturated by brute-force retrieval and frontier models.
file: `docs/core-concepts/memory-evaluation.mdx`
> - **Token efficiency matters as much as accuracy.** A system that scores 95% using 25K tokens per query isn't comparable to one scoring 90% using 7K tokens. Report mean tokens per query alongside scores.
> - **Compare at equal constraints.** Always compare systems using the same retrieval budget, the same model, and the same latency budget. A frontier model at maximum recall is not comparable to a smaller production-grade model at production-realistic retrieval depth.

### 5. technique: Memory writes are ADD-only: one LLM call extracts new facts given related existing memories, the last 10 session messages and the new turn; nothing is updated or deleted automatically, and exact repeats are dropped by MD5 hash.
file: `mem0/memory/main.py`
> last_messages = self.db.get_last_messages(session_scope, limit=10)
file: `mem0/memory/main.py`
> # Phase 2: LLM extraction (single call)
file: `mem0/memory/main.py`
> mem_hash = hashlib.md5(text.encode()).hexdigest()
> if mem_hash in existing_hashes or mem_hash in seen_hashes:
file: `docs/core-concepts/memory-evaluation.mdx`
> The key architectural decision is **ADD-only extraction**. New facts are stored alongside old ones. Nothing is overwritten or deleted. When information changes, both the old and new facts survive. This preserves temporal context and eliminates information loss from premature consolidation.

### 6. technique: Existing memory UUIDs are replaced by small integer ids before they go into the extraction prompt, so the model references short ids it cannot garble, and they are mapped back afterwards.
file: `mem0/memory/main.py`
> # Map UUIDs to integers (anti-hallucination)
> existing_memories = []
> uuid_mapping = {}
> for idx, mem in enumerate(existing_results):
> uuid_mapping[str(idx)] = mem.id
> existing_memories.append({"id": str(idx), "text": mem.payload.get("data", "")})

### 7. technique: The extraction prompt makes facts self-contained over time: every relative date is resolved against the conversation's observation date, never the current date.
file: `mem0/configs/prompts.py`
> CRITICAL: "User went to Paris last week" is useless 6 months later. "User went to Paris the week of May 15, 2023" is meaningful forever. Always ground relative references to specific dates.
file: `mem0/configs/prompts.py`
> Today's system date. May be years after Observation Date. Do NOT use this to resolve temporal references in messages — only Observation Date grounds user and assistant statements.

### 8. technique: The extractor also stores what the assistant said (recommendations, plans, agreements), framed in the user's terms, but not vague characterizations or acknowledgments.
file: `mem0/configs/prompts.py`
> You extract from BOTH user and assistant messages. User messages reveal personal facts, preferences, plans, and experiences. Assistant messages contain recommendations, plans, suggestions, and actionable information the user may later reference.
file: `mem0/configs/prompts.py`
> - Vague assistant characterizations ("you seem passionate", "that sounds stressful") unless the user explicitly confirms them

### 9. technique: OSS retrieval gates candidates on semantic score, then adds a sigmoid-normalized BM25 score and an entity boost weighted 0.5, divided by the maximum possible sum (2.5 with all signals); the BM25 sigmoid midpoint shifts with query length.
file: `mem0/utils/scoring.py`
> ENTITY_BOOST_WEIGHT = 0.5
file: `mem0/utils/scoring.py`
> Threshold gates the semantic score BEFORE combining -- candidates
> below the threshold are excluded even if BM25/entity would boost them.
file: `mem0/utils/scoring.py`
> - Semantic + BM25 + entity: max_possible = 2.5
file: `mem0/utils/scoring.py`
> Longer queries tend to have higher raw BM25 scores, so we adjust
> the sigmoid midpoint and steepness accordingly.

### 10. technique: Entities extracted from each new memory are deduplicated by exact normalized text or embedding similarity of at least 0.95, and each entity record keeps the ids of the memories that mention it.
file: `mem0/memory/main.py`
> semantic_match = matches[0] if matches and matches[0].score >= 0.95 else None
> match = exact_match or semantic_match
file: `mem0/memory/main.py`
> payload["linked_memory_ids"] = sorted(linked)

### 11. instance: The docs describe a temporal-reasoning signal and graph memory in retrieval, but in the OSS SDK temporal parameters raise an error and graph memory was removed; the reported scores come from the platform. (unmeasured)
file: `mem0/memory/main.py`
> timestamp (Any, optional): Platform-only temporal parameter. Not supported in OSS.
file: `docs/migration/oss-v2-to-v3.mdx`
> - **Graph memory moved to Platform**: The external graph store integration is removed from OSS; graph memory is now a built-in, always-on [Mem0 Platform feature](/platform/features/graph-memory)
