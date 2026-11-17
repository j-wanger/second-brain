---
repo: basicmachines-co__basic-memory
url: https://github.com/basicmachines-co/basic-memory
commit: 41461f52e162b99e1f92b2098325b2eb7f4f5cab
studied: 2026-11-16
files_read: [README.md, docs/COMPACT_DISCOVERY.md, docs/cloud-semantic-search-value.md, docs/semantic-search-test-log.md, docs/multilingual-embedding-benchmark.md, docs/PI_MEMORY_E2E_RESULTS.md, benchmarks/README.md, benchmarks/docs/benchmarks.md, benchmarks/src/basic_memory_benchmarks/agent_tasks/driver.py, benchmarks/src/basic_memory_benchmarks/agent_tasks/loop.py, benchmarks/src/basic_memory_benchmarks/scoring/qa.py, plugins/claude-code/DESIGN.md, plugins/claude-code/hooks/session_start.py, plugins/claude-code/hooks/pre_compact.py, src/basic_memory/cli/commands/hook.py, src/basic_memory/hooks/envelope.py, src/basic_memory/mcp/tools/search.py, src/basic_memory/repository/search_reader.py]
---
A local-first agent memory system: Markdown notes as source of truth, indexed into a knowledge graph with FTS plus vector search, exposed over MCP, with harness hooks (Claude Code, Codex, Pi) that brief the agent at session start and checkpoint before compaction, plus a memory benchmark suite.

## Items

### 1. technique: Session-start briefing built from parallel structured metadata queries (active tasks, open decisions, recent typed session checkpoints) rather than fuzzy text search, capped at MAX_BRIEF_CHARS = 10_000
file: `src/basic_memory/cli/commands/hook.py`
>     results = await asyncio.gather(
>         _query(project, note_types=["task"], filters={"status": "active"}),
>         _query(project, note_types=["decision"], filters={"status": "open"}),
>         *session_queries,
file: `src/basic_memory/cli/commands/hook.py`
> MAX_BRIEF_CHARS = 10_000
file: `plugins/claude-code/DESIGN.md`
> **Parallel queries — structured metadata search, not fuzzy full-text.** This is the multiplier: because the plugin ships schemas (§4.5) that stamp `type` and `status` onto every note it writes, recall is *deterministic*. We ask for exactly the notes that matter, not "things that look textually similar to the cwd."

### 2. technique: Injected memory context ends with a "recall prompt" telling the agent to search memory before answering recall questions and to capture decisions as typed notes; the design claims agents ignore injected context without it
file: `src/basic_memory/cli/commands/hook.py`
>             "You have Basic Memory available for this project. Before answering recall "
>             'questions ("what did we decide", "where did we leave off"), search the graph '
>             "first — prefer structured filters (bm_search with type/status). When the "
>             "user makes a material decision, capture it as a note with type: decision. "
file: `plugins/claude-code/DESIGN.md`
> The trailing instruction block is **the recall prompt** — without it, agents ignore injected context. Customizable via `settings.json` (`recallPrompt` key).

### 3. technique: Before context compaction, a hook writes an extractive checkpoint note (opening request plus recent turns, no LLM call) with typed frontmatter so the next session's structured recall finds it; the design doc instead names an LLM summary as the default
file: `src/basic_memory/cli/commands/hook.py`
>     Extractive cut: the opening request and most recent turns lifted straight
>     from the transcript — no LLM call. Frontmatter carries status/started so
>     structured recall (session-start) finds it with metadata filters, and is
file: `plugins/claude-code/DESIGN.md`
> - **Default is now a real summary**, not extractive heuristics. The hook can call out to summarize the transcript into a proper SessionNote. `preCompactCapture: "summarized"` becomes the sensible default; `"extractive"` stays as a fast fallback option.

### 4. technique: Memory hooks fail open: every failure exits cleanly so a memory outage never blocks the agent session, and an empty or human-less checkpoint is skipped
file: `src/basic_memory/cli/commands/hook.py`
>     Trigger: any failure escaping a hook verb.
>     Why: hooks are advisory and must never disrupt an agent session (SPEC-55);
file: `src/basic_memory/cli/commands/hook.py`
>     # Why: an empty or human-less checkpoint is worse than none. Outcome: no-op.

### 5. technique: Compact discovery mode strips note bodies and matched excerpts from search results, keeping ids and paths, so the agent picks notes before reading targeted line ranges
file: `src/basic_memory/mcp/tools/search.py`
> def _compact_search_response(response: SearchResponse) -> SearchResponse:
>     """Keep discovery identities and pagination without repeating source prose."""
file: `docs/COMPACT_DISCOVERY.md`
> Compact search reduces model-visible output, not database search work. Compact
> context also skips loading observations on the server (`include_observations=false`
> on the `/memory` endpoint); the graph traversal itself is unchanged.
> Neither imposes a fixed token limit: titles, metadata, and the number of graph
> items still affect response size. Use pagination and targeted note reads to bound

### 6. technique: Hybrid retrieval fuses lexical and vector scores as max + 0.3 * min, keeping the dominant signal and rewarding agreement between the two
file: `src/basic_memory/repository/search_reader.py`
> FUSION_BONUS = 0.3
> FUSION_FORMULA_VERSION = "max+0.3*min/v1"
file: `src/basic_memory/repository/search_reader.py`
>     The formula preserves the dominant signal and rewards dual-source agreement. A bare

### 7. technique: Agent memory eval headline is total agent tokens over all attempted tasks divided by tasks completed (n/a, never 0, when none complete), always shown beside pass rate; errored tasks keep their spent tokens but are excluded from means
file: `benchmarks/src/basic_memory_benchmarks/agent_tasks/driver.py`
>         # Headline: tokens over ALL attempted tasks per completed task; None
>         # (rendered "n/a"), never 0, when nothing completed.
>         tokens_per_completed_task=round(total_tokens / len(passed_rows), 1)
file: `benchmarks/docs/benchmarks.md`
> in one table so accuracy can never appear alone. Judge tokens (if a judge is
> configured) are accounted separately and never enter the headline.
file: `benchmarks/src/basic_memory_benchmarks/agent_tasks/loop.py`
>     driver can keep the tokens and per-turn records already spent on the
>     errored task — real cost is never discarded just because the task died.

### 8. technique: Cross-surface agent eval fairness contract: same tasks, model, turn/token/time budgets, checksummed corpus, one prompt preamble, a fixed TOOL_RESULT_MAX_CHARS = 8_000 tool-result cap and deterministic tool-schema order
file: `benchmarks/src/basic_memory_benchmarks/agent_tasks/loop.py`
> # Fixed for both surfaces — part of the fairness contract (disclosed in docs).
> TOOL_RESULT_MAX_CHARS = 8_000
file: `benchmarks/docs/benchmarks.md`
> Same tasks, same model spec, same budgets (`--max-turns`, `--max-total-tokens`,
> `--task-timeout`; the wall clock is also re-checked between tool dispatches so
> one many-call assistant turn cannot overrun it), same corpus snapshot
> (checksummed into the manifest), one
> fixed prompt preamble, a fixed tool-result truncation cap
> (`TOOL_RESULT_MAX_CHARS`), and deterministic tool-schema ordering (the
> surface allowlist order).

### 9. technique: Memory QA scoring: the answerer must reply with an exact abstain sentinel when retrieved memories lack the answer, and the judge credits abstention only when the gold answer marks the question unanswerable
file: `benchmarks/src/basic_memory_benchmarks/scoring/qa.py`
> - If the memories do not contain the information needed to answer, reply with
>   exactly: {abstain}
file: `benchmarks/src/basic_memory_benchmarks/scoring/qa.py`
> FIRST, handle the unanswerable case. If the gold answer indicates the
> information is NOT available (e.g. "no information", "not mentioned", "cannot
> be determined"), then judge ONLY on whether the candidate declines:
> - correct = true if the candidate also declines / abstains (e.g. "{abstain}").
> - correct = false if the candidate asserts a specific factual answer.

### 10. finding: Judge model choice flips verdicts: on a replayed answer that held the gold phrase nearly verbatim, Sonnet 4.6 judged INCORRECT 3/3 and Opus 4.6 CORRECT 3/3
file: `benchmarks/docs/benchmarks.md`
>    Sonnet 4.6 because, on a replayed dp_001/q05 verdict where the agent's
>    answer contained the gold phrase nearly verbatim, Sonnet 4.6 returned
>    INCORRECT 3/3 and Opus 4.6 CORRECT 3/3 (2026-09-03). Claude 5 models
limits: one replayed question, 3 trials per model; used to pick the judge, not a general comparison.

### 11. finding: Memory benchmark answer keys are noisy: an external audit found 156 answer-key errors in LoCoMo's 1,540 usable questions; an in-repo audit of 20 of 45 xAFS questions corrected 4 and found the tasks closer to file-and-line lookup than memory recall
file: `benchmarks/README.md`
> found 156 answer-key errors in LoCoMo's 1,540 usable questions — hallucinated
> facts, temporal arithmetic mistakes, attribution errors, and wrong evidence
> citations. Published LoCoMo numbers should score against the corrected key and
> say so.
file: `benchmarks/docs/benchmarks.md`
> Audit of 2026-09-03 (`benchmarks/datasets/xafs/audit-2026-09-03.md`): 20 of
> 45 questions across dp_001–dp_005, read against every gold file in full. 16
> keep, 4 corrected gold answers, 0 exclusions. Every gold answer carried the
> correct core value; the corrections remove over-specification (a computed
> vs documented total, a gloss the source does not contain, a time of day the
> sources contradict) and one false premise in a prompt. Observations: the
> tasks are closer to file-and-line lookup than memory recall (4/4 dp_004
limits: LoCoMo figure is from the external Penfield Labs audit (April 2026), not re-measured here; xAFS audit sampled 20 of 45 questions; xAFS treated as a secondary dataset, "treat few-point differences as noise".

### 12. finding: Swapping BGE-small-English for multilingual MiniLM at a 0.55 similarity cutoff cut negative-query false positives from 0.7500 to 0.0000 and raised cross-language recall@5 from 0.8571 to 1.0000, but chunk-boundary recall@5 fell from 0.5000 to 0.0000
file: `docs/multilingual-embedding-benchmark.md`
> | Negative queries | false positive | 0.7500 | 0.0000 |
> | Same-language | MRR@10 | 0.8333 | 1.0000 |
> | Cross-language | recall@5 | 0.8571 | 1.0000 |
> | Cross-language | MRR@10 | 0.7762 | 1.0000 |
> | English baseline | MRR@10 | 1.0000 | 1.0000 |
> | Chunk boundary | recall@5 | 0.5000 | 0.0000 |
file: `docs/multilingual-embedding-benchmark.md`
> `multilingual-retrieval-v2` contains 17 notes and 23 judged queries covering English, Chinese,
file: `docs/multilingual-embedding-benchmark.md`
> without introducing a negative-query false positive; the Japanese same-language and mixed-language
> queries remain below the cutoff. A model switch therefore needs an explicit similarity-threshold
> decision and long-document validation rather than inheriting 0.55 without measurement.
limits: 17 notes, 23 judged queries; "directional model evidence", not a scale test; FastEmbed 0.8.0 pooling change means results are not portable across provider versions; Apple Silicon, single machine.

### 13. instance: Lifecycle-hook events are kept as raw trace on a promotion ladder (raw, summarized, candidate, accepted/rejected) so agents propose memory rather than silently creating it; only the raw stage is defined in code (unmeasured)
file: `src/basic_memory/hooks/envelope.py`
> # Promotion ladder: raw -> summarized -> candidate -> accepted / rejected.
> # Agents propose memory; they don't silently create it.
> PROMOTION_RAW = "raw"
file: `src/basic_memory/hooks/envelope.py`
> Envelopes are trace, not memory: they remain ``promotion_status: raw`` and are
> archived locally rather than promoted into the graph.
