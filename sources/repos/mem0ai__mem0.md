---
repo: mem0ai__mem0
url: https://github.com/mem0ai/mem0
commit: 753496cf1435d76c3a711f3af51303f7fdcb6420
studied: 2026-11-16
files_read: [README.md, docs/core-concepts/memory-evaluation.mdx, docs/core-concepts/how-it-works.mdx, docs/migration/oss-v2-to-v3.mdx, mem0/memory/main.py, mem0/utils/scoring.py, mem0/configs/prompts.py, docs/platform/features/dream.mdx, docs/platform/features/memory-decay.mdx, docs/platform/features/temporal-reasoning.mdx, docs/platform/features/advanced-retrieval.mdx, docs/platform/features/feedback-mechanism.mdx, docs/platform/features/memory-expiration.mdx, docs/platform/features/group-chat.mdx, docs/platform/features/graph-memory.mdx, docs/open-source/features/custom-instructions.mdx, docs/migration/platform-v2-to-v3.mdx, docs/vibecoding.mdx, AGENTS.md, mem0/utils/entity_extraction.py, mem0/reranker/llm_reranker.py, mem0/proxy/main.py, skills/AGENTS.md, skills/mem0-integrate/SKILL.md, skills/mem0-integrate/references/pipeline.md, skills/mem0-integrate/references/subagent-prompts.md, skills/mem0-test-integration/SKILL.md, skills/mem0/references/architecture.md, integrations/claude-code-plugin/README.md, integrations/claude-code-plugin/hooks/hooks.json, integrations/claude-code-plugin/core/hook_runner.py, integrations/claude-code-plugin/core/memory_core.py, integrations/claude-code-plugin/agents/sidekick.md]
deepened: 2026-11-16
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

### 12. instance: Platform "Dream" consolidates memory in the background without deleting anything: contradicted facts are marked superseded and linked to the newer fact, near-duplicates are merged into a canonical memory, and opt-in synthesis writes pattern memories that link back to their sources, for users with at least 20 memories. (unmeasured)
file: `docs/platform/features/dream.mdx`
> When a user tells you something that **contradicts** an earlier memory ("I moved to Berlin" after an earlier "I live in Lisbon"), Dream marks the older memory as **superseded** and links it to the newer fact that replaced it. Superseded memories are not deleted and not hidden by default. A normal `search` or `get` still returns them alongside your active memories, badged as superseded, so you keep the full history. When you want only the current truth, ask for it explicitly with `latest_only=true` (see [How reads change](#how-reads-change-with-dream) below). Supersede runs automatically as part of adding memories, on every plan.
file: `docs/platform/features/dream.mdx`
> - Each pattern memory keeps a link back to the specific memories it was distilled from, so an insight is always traceable to its evidence.
file: `docs/platform/features/dream.mdx`
> - **Enough to work with:** a user must have at least **20** memories before Synthesis considers them. Below that threshold there isn't a meaningful pattern to distill yet.

### 13. instance: Platform memory decay is a bounded ranking bias, not a filter: each memory's access history (last 20 touches) yields a factor from 0.3x to 1.5x applied after the threshold, over a candidate pool widened to top_k x 3 (floor 50). (unmeasured)
file: `docs/platform/features/memory-decay.mdx`
> It is **a soft ranking bias, never a filter.** Decay never zeroes a candidate out: at worst it scales its score by `0.3×`. Anything that would have surfaced without decay can still surface with decay on, just with a different ranking among similarly-scored results.
file: `docs/platform/features/memory-decay.mdx`
> 1. Widens the candidate pool (`top_k × 3`, with a floor of 50) so reordering has room.
file: `docs/platform/features/memory-decay.mdx`
> The bounds matter: `0.3` is the floor and `1.5` is the ceiling, so decay can meaningfully reorder candidates without ever dominating the underlying relevance score.
file: `docs/platform/features/memory-decay.mdx`
> 6. Records a fire-and-forget reinforcement against each returned memory: its access history grows by one, capped at the most recent 20 touches.
file: `docs/platform/features/memory-decay.mdx`
> This release is deliberately the simplest version of decay we could ship: every memory contributes to ranking through its access history alone, so the signal can be evaluated in isolation. On the roadmap:

### 14. technique: Memory expiration hides rather than deletes: list reads skip memories past their UTC expiration date, an unparseable date counts as not expired (fail open), and search over-fetches max(limit x 4, 60) candidates before filtering.
file: `mem0/memory/main.py`
> try:
> return date.fromisoformat(str(expiration_date)) < datetime.now(timezone.utc).date()
> except ValueError:
> return False
file: `mem0/memory/main.py`
> internal_limit = max(limit * 4, 60)
file: `docs/platform/features/memory-expiration.mdx`
> **Expiration hides a memory, it does not delete it.** The record stays in storage untouched. `search()` and `get_all()` skip it, fetching it by ID still returns it, and clearing the date brings it straight back.

### 15. technique: Query-side entity boosting uses no LLM: spaCy rules extract up to 8 entities from the query, each is embedded and matched against the entity store at similarity of at least 0.5 (top_k 500), and the linked memories get a boost.
file: `mem0/utils/entity_extraction.py`
> Entity extraction from text using spaCy NLP.
file: `mem0/memory/main.py`
> # Deduplicate entities (max 8)
file: `mem0/memory/main.py`
> query=entity_text, vectors=embedding, top_k=500, filters=search_filters
file: `mem0/memory/main.py`
> if similarity < 0.5:

### 16. technique: The LLM reranker scores each memory pointwise from 0.0 to 1.0 with a rubric system prompt, truncates query and document to 4000 characters, sends them as a separate user message, clamps the score and falls back to a neutral 0.5 on failure.
file: `mem0/reranker/llm_reranker.py`
> # Maximum character length for query and document inputs to prevent prompt flooding.
> _MAX_INPUT_LEN = 4000
file: `mem0/reranker/llm_reranker.py`
> # Truncate inputs to prevent prompt flooding, then send as separate
> # system/user messages so instructions cannot be overridden by user data.
file: `mem0/reranker/llm_reranker.py`
> # Fallback: assign neutral score if scoring fails
> logger.warning("LLM reranking failed for a document, assigning neutral score: %s", e)
> scored_doc = doc.copy()
> scored_doc['rerank_score'] = 0.5
file: `mem0/reranker/llm_reranker.py`
> return min(max(score, 0.0), 1.0)  # Clamp between 0.0 and 1.0

### 17. technique: The OpenAI-compatible chat proxy builds the memory search query from only the last 6 messages, writes the conversation to memory in a background thread, and puts retrieved memories beside the user question in the prompt.
file: `mem0/proxy/main.py`
> # Currently, only pass the last 6 messages to the search API to prevent long query
> message_input = [f"{message['role']}: {message['content']}" for message in messages][-6:]
> # TODO: Make it better by summarizing the past conversation
file: `mem0/proxy/main.py`
> threading.Thread(target=add_task, daemon=True).start()
file: `mem0/proxy/main.py`
> return f"- Relevant Memories/Facts: {memories_text}\n\n- Entities: {entities}\n\n- User Question: {messages[-1]['content']}"

### 18. finding: Replacing two-pass extraction (extract + merge, with UPDATE/DELETE) by single-pass ADD-only extraction halved p50 extraction latency (~2.0s to ~1.0s); the migration guide gives LoCoMo 71.4 to 91.6 and LongMemEval 67.8 to 93.4, lower than the README's 92.5 and 94.4.
file: `docs/migration/platform-v2-to-v3.mdx`
> | **Extraction** | Two LLM passes (extract + merge) | Single-pass ADD-only (one LLM call) |
> | **Memory mutations** | ADD, UPDATE, DELETE | ADD only: nothing is overwritten or deleted |
file: `docs/migration/platform-v2-to-v3.mdx`
> | **LoCoMo Overall** | 71.4 | **91.6** (+20.2) |
> | **LongMemEval Overall** | 67.8 | **93.4** (+25.6) |
> | **Extraction latency (p50)** | ~2.0s | **~1.0s** |
file: `docs/migration/platform-v2-to-v3.mdx`
> All benchmarks were run on a production-representative stack: deliberately avoiding frontier models to keep numbers representative of real production workloads.
file: `README.md`
> | **LoCoMo** | 71.4 | **92.5** | 7.0K  | 0.88s  |
> | **LongMemEval** | 67.8 | **94.4** | 6.8K  | 1.09s  |
limits: managed platform; model stack not named; vendor-run; the two docs report different scores for the same "new algorithm" with no note on which run or version each is; the latency gain is not separated from other v3 changes (hybrid retrieval, agent facts).

### 19. technique: The integration skill runs a gated pipeline: implementation goes to a fresh-context subagent with a verbatim prompt and no access to the main agent's reasoning, reviewed at most 3 times; a self-healing loop gets 3 attempts per failing category (hard cap 10), reverts any fix that breaks a different check, and never touches a pre-existing test failure.
file: `skills/mem0-integrate/references/pipeline.md`
> - **No access** to the main agent's reasoning trace or scratchpad.
file: `skills/mem0-integrate/references/pipeline.md`
> - Max 3 review loops. Beyond that, exit code 4 with the last diff and the
> reviewer feedback.
file: `skills/mem0-integrate/references/pipeline.md`
> - A *different* check now failing, that is a regression. Revert the heal
> commit (`git revert HEAD --no-edit`), record it in
> `.mem0-integration/heal-trace.md`, exit code 6.
file: `skills/mem0-integrate/references/pipeline.md`
> 5. **Bounded iterations.** Default 3 attempts per failing category, override
> with `--heal-max N` (hard cap 10). On exhaustion, exit code 6 with the full
> attempt trace: each diff, each scorecard, final log tail.
file: `skills/mem0-integrate/references/subagent-prompts.md`
> Pass these verbatim. They are the only contract a fresh-context subagent gets,
> so paraphrasing them drops constraints the review step then has to catch.
file: `skills/mem0-integrate/SKILL.md`
> 6. **The null hypothesis wins.** If no additive, gated fit exists after
> step 6 (plan), exit with code 1 and a rationale. A bad PR is worse
> than no PR.

### 20. technique: Agent-written changes are verified for non-invasiveness in two passes: with the feature flag unset every pre-existing test must pass (a hard fail the heal loop may not patch), with it set the new tests and smoke runs must pass; new tests must fail before implementation, and the verifier states it catches only compile and runtime bugs.
file: `skills/mem0-test-integration/SKILL.md`
> - **Pass A — flag unset.** All pre-existing tests must pass, smoke/E2E
> skip. The repo must behave like `main`. Any failure here is a
> **hard fail** — do not let the self-heal loop attempt a patch.
> - **Pass B — flag set.** New tests must pass, smoke and E2E run.
file: `skills/mem0-test-integration/SKILL.md`
> This skill ONLY catches compile and runtime bugs by design. Logical
> integration errors — wrong data stored, wrong time retrieved, wrong
> user scoping — are on the human reviewer.
file: `skills/mem0-integrate/references/pipeline.md`
> Run the tests. They **must fail**. If they pass before any implementation, the
> tests are wrong. Rewrite them.

### 21. instance: Skills are size-budgeted because the entry file loads in full on every trigger: SKILL.md stays under 500 lines and the rest moves to on-demand references (one skill went from 620 to 220 lines); paired skills share state only through files, never conversation context. (unmeasured)
file: `skills/AGENTS.md`
> `SKILL.md` is loaded in full every time the skill fires, so it is the expensive file. Keep it **under 500 lines**. Everything past the decision-making core belongs in `references/`, which the agent loads only when it needs that topic.
file: `skills/AGENTS.md`
> `mem0-integrate` is the one skill that needed splitting: it was 620 lines, now
> 220, with the ten-step mechanics in `references/pipeline.md` and the two
file: `skills/AGENTS.md`
> `mem0-integrate` and `mem0-test-integration` are **loosely coupled**: they share state only through `.mem0-integration/` files, never through conversation context.

### 22. technique: The Claude Code plugin captures sessions through hooks with no model call and flushes them to memory in a detached worker once 5 exchanges, 10 messages or 40000 characters accumulate (never splitting an exchange), on PreCompact and SessionEnd, with extraction requests capped at 24000 tokens.
file: `integrations/claude-code-plugin/core/memory_core.py`
> CHECKPOINT_EXCHANGES = 5
> CHECKPOINT_MESSAGES = 10
> CHECKPOINT_SOURCE_CHARS = 40000
> DEFAULT_MAX_CONTEXT_CHARS = 4000
> MAX_EXTRACTION_INPUT_TOKENS = 24000
file: `integrations/claude-code-plugin/core/memory_core.py`
> """Select one ordered extraction block without splitting an exchange."""
file: `integrations/claude-code-plugin/hooks/hooks.json`
> "command": "python3 \"${CLAUDE_PLUGIN_ROOT}/adapters/claude/hook.py\" flush --reason pre-compact --plugin-data-dir \"${CLAUDE_PLUGIN_DATA}\"",
file: `integrations/claude-code-plugin/README.md`
> 1. **Capture.** Hooks save the main agent's activity locally: user messages, Claude's answers, changed file paths, and short test/build results. Capture does not call a model. Sidekick assignments and completed responses are recorded separately as supporting evidence.

### 23. technique: Automatic recall runs once per session: on the first user prompt, if it has at least 20 characters, the raw prompt is the query (no model rewrites it), 5 memories are searched with a 2-second timeout and injected as additional context; later recall is an explicit read-only search tool.
file: `integrations/claude-code-plugin/core/hook_runner.py`
> """Search once before the agent handles the first prompt in a session."""
file: `integrations/claude-code-plugin/core/hook_runner.py`
> minimum_query_chars = int(os.environ.get("MEM0_CODE_MIN_QUERY_CHARS", "20"))
file: `integrations/claude-code-plugin/core/hook_runner.py`
> store, repo, session_id, bounded(prompt, 6000),
> top_k=5, operation="first-prompt-search", timeout=2,
file: `integrations/claude-code-plugin/README.md`
> - **MCP server replaced.** Nine read/write tools replaced by the single read-only `search_memories` tool.

### 24. technique: Coding-agent memory is split into a shared per-repo project pool and a private per-user pool, each with its own extraction instructions; project memory keeps only accepted or completed changes, treats subagent output as evidence rather than decisions, and returns nothing when nothing was established.
file: `integrations/claude-code-plugin/core/memory_core.py`
> Use the coding agent's final response for conclusions about current repository behavior. Do not save proposed or recommended changes unless the user accepted them or the coding agent completed them. Treat subagent responses as supporting repository evidence, not as decisions.
file: `integrations/claude-code-plugin/core/memory_core.py`
> Write in the third person about the user, not about the repository, the assistant, the session, or the task. Do not save repository facts, project decisions, commands, or what was built.
file: `integrations/claude-code-plugin/README.md`
> - **Shared project memory** (`agent_id`): one namespace per repo, scoped by `app_id`. Stores conventions, decisions, constraints, working commands, and failed commands with their fixes. Everyone on the repo reads and writes the same pool. Never carries a `user_id`. Directory information is stored in metadata for directory-scoped searches.

### 25. technique: A cheaper Sonnet sidekick subagent works in its own Git worktree to save the main session's cost: it must stay in scope, commit locally, and end with a fixed report (outcome, files, validation, remaining risk, commit, worktree); corrections go back to the same sidekick so it keeps what it learned.
file: `integrations/claude-code-plugin/agents/sidekick.md`
> model: sonnet
> effort: medium
file: `integrations/claude-code-plugin/agents/sidekick.md`
> isolation: worktree
file: `integrations/claude-code-plugin/agents/sidekick.md`
> Complete only the work the main agent assigned. Do not make related improvements just
> because they seem useful or low-risk; report them separately. Before returning,
> compare your changes with the request and remove changes that were not requested.
file: `integrations/claude-code-plugin/agents/sidekick.md`
> Keep the report concise enough for the main agent to review one diff without repeating
> your investigation.
file: `integrations/claude-code-plugin/README.md`
> The main agent reviews the result. Corrections go back to the same sidekick so it keeps what it learned. Changes stay in the sidekick's worktree until the main agent reviews and copies them over.

### 26. instance: Memory attribution follows explicit scope ids, not message metadata: each extracted fact carries user_id or agent_id by who said it, never both, so an AND filter on both returns nothing, and a message's name field does not split a group chat into profiles. (unmeasured)
file: `skills/mem0/references/architecture.md`
> `app_id` and `run_id` are stored on every record the call produces. `user_id` and `agent_id` behave differently on the default extraction path: each extracted fact is attributed to whoever stated it, so a record carries `user_id` (from `user` messages) or `agent_id` (from `assistant` messages), not both. Only Direct Import (`infer=False`) writes both on one record.
file: `docs/platform/features/group-chat.mdx`
> The `name` field is stored as extraction context only. Attribution follows the `user_id`/`agent_id`/`run_id` you pass to `add()`, never the `name`. Passing two different names in one `add()` call does **not** split the memories across two profiles:

### 27. instance: Graph memory was rebuilt from typed relations in an external graph database into schema-free entity co-occurrence links that only boost ranking, with no separate graph payload. (unmeasured)
file: `docs/platform/features/graph-memory.mdx`
> Graph Memory captures **which entities your memories are about and how they connect through shared context**. It does not assign typed, labeled relationships between entities (it won't, for example, record a "manages" edge from one person to another); connections are inferred from co-occurrence rather than declared. This is what makes it schema-free and zero-configuration.
file: `docs/platform/features/graph-memory.mdx`
> Graph Memory affects **ranking**, not the response shape. Search results come back in the normal format with a combined `score`; there is no separate graph payload to parse.

### 28. instance: Rerank only where a single top result reaches the prompt, since reranking adds latency (the docs give 150-200ms in one place and 200-400ms in another); scanned result lists use plain search. (unmeasured)
file: `docs/platform/features/advanced-retrieval.mdx`
> # Precision path - use when only the top result reaches the user, e.g. an
> # agent that injects a single fact into a prompt. Reranking (see above)
> # re-scores every match and moves the closest one to position 1, at the
> # cost of ~150-200ms added latency.
file: `docs/migration/platform-v2-to-v3.mdx`
> Reranking is `false` by default, the same as on v2. If your application depends on reranked results, pass `rerank=True` to your search calls. Note that reranking adds latency (~200-400ms) but can improve ordering quality for complex queries.
