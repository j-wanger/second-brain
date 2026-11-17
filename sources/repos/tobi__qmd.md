---
repo: tobi__qmd
url: https://github.com/tobi/qmd
commit: 86d2365d17fc682e491c2c53d1e4a884aee8682a
studied: 2026-11-16
files_read: [README.md, DESIGN.md, CLAUDE.md, CHANGELOG.md, finetune/README.md, finetune/SCORING.md, finetune/experiments/grpo/README.md, finetune/reward.py, finetune/evals/queries.txt, skills/qmd/SKILL.md, src/store.ts, src/mcp/server.ts, src/cli/qmd.ts, test/eval.test.ts, test/eval-deep-research.ts]
---
QMD is a local hybrid search engine (BM25 + vector + LLM query expansion + LLM reranking) over markdown collections, exposed as CLI, SDK and MCP server so agents can retrieve from personal knowledge bases.

## Items

### 1. technique: Skip the costly LLM query-expansion step when a cheap BM25 probe already gives a strong, clearly separated top hit (score >= 0.85, gap >= 0.15); disable the shortcut when the caller supplies an intent.
file: `src/store.ts`
> // Hybrid query: strong BM25 signal detection thresholds
> // Skip expensive LLM expansion when top result is strong AND clearly separated from runner-up
> export const STRONG_SIGNAL_MIN_SCORE = 0.85;
> export const STRONG_SIGNAL_MIN_GAP = 0.15;
file: `src/store.ts`
> // Step 1: BM25 probe — strong signal skips expensive LLM expansion
> // When intent is provided, disable strong-signal bypass — the obvious BM25
> // match may not be what the caller wants (e.g. "performance" with intent
> // "web page load times" should NOT shortcut to a sports-performance doc).

### 2. technique: Position-aware blending of retrieval rank and LLM reranker score: RRF ranks up to 3 keep 0.75 retrieval weight, up to 10 keep 0.60, later ranks 0.40, so a reranker cannot overturn high-confidence retrieval hits.
file: `src/store.ts`
> // Step 7: Blend RRF position score with reranker score
> // Position-aware weights: top retrieval results get more protection from reranker disagreement
file: `src/store.ts`
>     if (rrfRank <= 3) rrfWeight = 0.75;
>     else if (rrfRank <= 10) rrfWeight = 0.60;
>     else rrfWeight = 0.40;
>     const rrfScore = 1 / rrfRank;
>     const blendedScore = rrfWeight * rrfScore + (1 - rrfWeight) * r.score;
file: `README.md`
> **Why this approach**: Pure RRF can dilute exact matches when expanded queries don't match. The top-rank bonus preserves documents that score #1 for the original query. Position-aware blending prevents the reranker from destroying high-confidence retrieval results.

Note: README says "Take top 30 candidates for reranking"; the code default is `RERANK_CANDIDATE_LIMIT = 40`.

### 3. technique: Rerank one keyword-selected chunk per candidate document instead of full bodies, since reranking cost scales with tokens; intent terms count 0.5 against query terms in chunk selection.
file: `src/store.ts`
> // Step 5: Chunk documents, pick best chunk per doc for reranking.
> // Reranking full bodies is O(tokens) — the critical perf lesson that motivated this refactor.
file: `src/store.ts`
>     // Pick chunk with most keyword overlap (fallback: first chunk)
>     // Intent terms contribute at INTENT_WEIGHT_CHUNK (0.5) relative to query terms (1.0)

### 4. technique: Drop a cached query expansion whose sub-queries all returned nothing, so a bad expansion is not replayed deterministically on every warm repeat.
file: `src/store.ts`
>   // Step 3c: drop a cached expansion whose sub-queries all came back empty —
>   // the dud is cached per (query, model), so left in place it deterministically
>   // replays the same misses on every warm repeat.

### 5. technique: MCP server instructions are generated from live index state (document count, collection names, missing embeddings) and kept short by emitting names only and pointing to a status tool for details.
file: `src/mcp/server.ts`
>  * Build dynamic server instructions from actual index state.
>  * Injected into the LLM's system prompt via MCP initialize (2025-era) and
>  * server/discover (2026-07-28) — gives the LLM immediate context about what's
>  * searchable without a tool call.
file: `src/mcp/server.ts`
>   // Emit names only — the per-collection doc counts and descriptions can run to ~1.5 KB
>   // across a dozen collections, and the same info is available on demand via the `status` tool.

### 6. technique: Hierarchical path context: human-written descriptions attached to the global scope and to path prefixes are concatenated general-to-specific and returned with every matching result, giving the agent provenance for choosing documents.
file: `src/store.ts`
>   // Collect ALL matching contexts (global + all path prefixes)
file: `src/store.ts`
>     // Sort by prefix length (shortest/most general first)
>     matchingContexts.sort((a, b) => a.prefix.length - b.prefix.length);
file: `README.md`
> # Add context to help with search results, each piece of context will be returned when matching sub documents are returned. This works as a tree. This is the key feature of QMD as it allows LLMs to make much better contextual choices when selecting documents. Don't sleep on it!

### 7. idea: The calling agent is a better query expander than a small built-in expansion model because it knows the goal, domain vocabulary and nearby-but-wrong concepts; have it author intent/lex/vec/hyde sub-queries itself.
file: `skills/qmd/SKILL.md`
> fields that you write yourself.** You are a better query expander than the
> built-in model: you know the user's actual goal, the domain vocabulary, and the
> nearby-but-wrong concepts to avoid.

### 8. instance: Search snippets are only leads; the agent must retrieve the full source and answer from it with path or docid citations. (unmeasured)
file: `skills/qmd/SKILL.md`
> Do not answer from snippets alone when the user needs facts, decisions, quotes,
> or nuance. Snippets are only leads.

### 9. technique: Rule-based reward (no LLM judge) for training a query-expansion model, heavily penalising dropped named entities: -30 when no lex line keeps an entity, -20 per entity absent from all output.
file: `finetune/reward.py`
>         else:
>             entity_score -= 30
>             deductions.append(f"lex missing entities: {entities}")
file: `finetune/reward.py`
>         if missing_entities:
>             penalty = len(missing_entities) * 20
file: `finetune/README.md`
> The reward function is entirely rule-based (no LLM judge) which makes it fast,
> deterministic, and suitable as an RL signal. See `SCORING.md` for the full rubric.

### 10. finding: SFT-only fine-tune of Qwen3-1.7B for query expansion scores 92.0% average on the rule-based rubric with 30/30 rated Excellent; eval token accuracy 93.8%.
file: `finetune/README.md`
> | Token accuracy (eval) | 93.8% |
file: `finetune/README.md`
> base_model: Qwen/Qwen3-1.7B
file: `finetune/README.md`
> | Model | Average Score | Excellent (30) |
> |-------|--------------|-----------------|
> | SFT | 92.0% | 30/30 |
limits: scored by the repo's own rule-based reward, not retrieval quality; README lists "31 test queries across 8 categories" while the table shows 30; GRPO "not tracked in this branch"; one model (Qwen3-1.7B, v2), single run.

### 11. finding: Right-sizing the reranker context to chunk size (40960 to 2048 tokens) cut memory 17x; parallel rerank contexts up to 2.7x faster.
file: `CHANGELOG.md`
> - Performance: parallel embedding & reranking via multiple LlamaContext
>   instances — up to 2.7x faster on multi-core machines.
file: `CHANGELOG.md`
> - Performance: right-sized reranker context (40960 → 2048 tokens, 17x less
>   memory) since chunks are capped at ~900 tokens.
limits: none stated (changelog claims; hardware and workload not given)

### 12. instance: Tool output written for humans (a redrawing download progress bar) was suppressed because it flooded agent transcripts with thousands of tokens. (unmeasured)
file: `CHANGELOG.md`
> - `qmd pull` (and implicit model downloads in `embed`/`query`) no longer print
>   node-llama-cpp's download progress bar. The bar redraws every few kilobytes
>   and flooded agent transcripts with thousands of tokens (#776).
