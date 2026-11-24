---
repo: headroomlabs-ai__headroom
url: https://github.com/headroomlabs-ai/headroom
commit: 038af599e1a3c5e7e6b3047781aaf9ba2bbbf8bd
studied: 2026-11-16
files_read: [README.md, wiki/benchmarks.md, wiki/ccr.md, wiki/LIMITATIONS.md, wiki/learn.md, REALIGNMENT/00-overview.md, REALIGNMENT/04-phase-B-live-zone.md, benchmarks/tool_search_vs_native/README.md, headroom/evals/README.md, headroom/transforms/content_router.py, headroom/cache/prefix_tracker.py, headroom/config.py, headroom/proxy/output_savings.py, headroom/learn/writer.py, crates/headroom-core/src/transforms/smart_crusher/config.rs, crates/headroom-core/src/transforms/smart_crusher/crushers.rs, docs/context-mode-integration-analysis.md, headroom/audit/reads.py, headroom/audit/maturation.py, docs/adr/0003-a1-b-release-benchmark.md, docs/adr/0004-black-box-release-benchmarks.md, headroom/transforms/read_maturation.py, headroom/transforms/read_lifecycle.py, REALIGNMENT/01-bug-list.md, REALIGNMENT/02-architecture.md, REALIGNMENT/07-phase-E-cache-stabilization.md, REALIGNMENT/12-decisions-needed.md, crates/headroom-proxy/src/cache_stabilization/tool_def_normalize.rs, crates/headroom-proxy/src/cache_stabilization/volatile_detector.rs, crates/headroom-proxy/src/cache_stabilization/drift_detector.rs, wiki/memory.md, headroom/proxy/memory_handler.py, headroom/memory/bridge_config.py, wiki/shared-context.md, wiki/LATENCY_BENCHMARKS.md, crates/headroom-core/src/signals/README.md, wiki/plans/dynamic-smart-crusher.md, crates/headroom-core/src/transforms/anchor_selector.rs, wiki/image-compression.md, wiki/text-compression.md, benchmarks/codemode_ab.py, benchmarks/results/index_proof_table.txt, CHANGELOG.md, headroom/learn/loops.py, benchmarks/text_crusher_quality_eval.py, headroom/image/trained_router.py]
deepened: 2026-11-16
---
A local library and proxy that compresses what coding agents send to the model (tool outputs, logs, JSON, files) with type-specific compressors, keeps originals retrievable by hash, and works to keep provider prefix caches stable. It reports compression, accuracy and live A/B cost benchmarks.

## Items

### 1. idea: Context compression should touch only the newest content blocks (the live zone) and never rewrite the cached prefix (system prompt, tool list, older turns); dropping or summarizing old messages busts the provider prompt cache on every event.
file: `REALIGNMENT/00-overview.md`
> The correct mental model — confirmed by an authoritative engineering guide and ten parallel deep-audit subagents — is the opposite: **"passthrough is sacred; compress only the live zone, type-aware, hash-keyed, position-preserving, with side-channel metadata."** The cache hot zone (system prompt, tools, old turns, reasoning/thinking/redacted/compaction items) is **never** touched.
file: `REALIGNMENT/00-overview.md`
> 3. **"CCR can mutate the cache hot zone (tools array, system prompt) on demand."** `headroom/ccr/tool_injection.py:302-328` only adds `ccr_retrieve` when content was compressed — tools list flips between requests.
file: `REALIGNMENT/00-overview.md`
> Fix: register `ccr_retrieve` on every request; route memory injection to the live zone tail; delete the cache_aligner rewrite path.

### 2. technique: Reversible compression (CCR): a compressed block ends with a marker giving item counts, a hash and a TTL; the original is cached locally and an injected headroom_retrieve tool returns it, with the proxy answering the call itself.
file: `headroom/config.py`
> inject_tool: bool = True  # Inject headroom_retrieve tool into tools array
file: `headroom/config.py`
> marker_template: str = (
>         "\n[{original_count} items compressed to {compressed_count}."
>         "{summary}"
>         " Retrieve more: hash={hash}."
>         " Expires in {ttl_minutes}m.]"
>     )
file: `wiki/ccr.md`
> **The client never sees CCR tool calls** — they're handled transparently.

### 3. technique: JSON-array compression picks K adaptively, spends 0.3 of K on the array start and 0.15 on the end, fills the rest by diverse sampling, and always keeps error-keyword and anomalous items even beyond the K budget.
file: `crates/headroom-core/src/transforms/smart_crusher/config.rs`
> first_fraction: 0.3,
>             last_fraction: 0.15,
file: `crates/headroom-core/src/transforms/smart_crusher/crushers.rs`
> /// 2. **Always keep**: error-keyword strings + length-anomaly strings.
> /// 3. **Boundary keep**: first K_first + last K_last.
> /// 4. **Stride-fill**: stride-based diverse sampling, dedup by content.
file: `crates/headroom-core/src/transforms/smart_crusher/crushers.rs`
> let cap = k_total + error_indices.len() + anomaly_indices.len();

### 4. technique: Code is protected from compression: code in the last 4 messages is never compressed, and all code is protected when the latest user message signals analysis intent (analyze, review, fix, debug).
file: `headroom/transforms/content_router.py`
> protect_recent_code: int = 4  # Don't compress CODE in last N messages (0 = disabled)
>     protect_analysis_context: bool = True  # Detect "analyze/review" intent, protect code
file: `wiki/LIMITATIONS.md`
> 3. **Analysis intent protection** (`protect_analysis_context=True`): If the most recent user message contains keywords like "analyze", "review", "explain", "fix", "debug", "optimize", "error", "bug" — ALL code in the conversation is protected

### 5. finding: In a live Claude Code A/B (63 MCP tools, 6-step task), keeping routinely used tools loaded instead of deferring them cost $0.255 vs native tool search $0.284 on the long task (-10%) and $0.046 vs $0.061 on the short task (-25%); each tool lookup re-reads the whole conversation.
file: `benchmarks/tool_search_vs_native/README.md`
> | long task, **after fixes** | $0.284 | **$0.284** | — | **$0.255 (−10%)** |
> | short task, **after fixes** | $0.061 | $0.062 | — | **$0.046 (−25%)** |
file: `benchmarks/tool_search_vs_native/README.md`
> - **A tool lookup costs a re-read of the whole conversation.** That holds for Claude
>   Code's ToolSearch, which takes an extra turn, and for Anthropic's server-side search,
>   which takes an extra sampling pass inside the same call (usage sums the iterations). A
>   schema that stays loaded costs about 0.1× its size per turn. So keeping a routinely
>   used tool loaded is far cheaper than looking it up.
file: `benchmarks/tool_search_vs_native/README.md`
> (`mcp_server.py`: GitHub, Jira, Slack, Datadog, PagerDuty and Confluence, 63 tools).
limits: n=3 after warmup, median; Claude Code 2.1.290, Sonnet 5.5, 2026-10-06; fake MCP servers whose schemas are terse compared with real servers, "so absolute savings here understate a real catalog"; 73 recorded runs all passed the task check.

### 6. finding: Server-side tool deferral that hides tool names made the model run 2–5 blind regex searches, each pulling in about 4.7K uncached tokens of schemas; Claude Code's client-side search, which lists deferred names, loads what it needs in one select.
file: `benchmarks/tool_search_vs_native/README.md`
> - **Server-side search without names searches blindly.** Claude Code tells the model the
>   deferred tool names, so it loads everything it needs in one `select:`. Headroom's
>   server-side deferral gives no names, and the model ran 2–5 regex searches. Each search
>   pulled in about 4.7K tokens of schemas, uncached.
limits: same benchmark as item 5 (n=3, Sonnet 5.5, fake MCP servers); observation, no per-arm token table for this effect.

### 7. finding: Compressing small MCP results backfired: a few-hundred-token Jira ticket lost its description, the model called retrieve and re-fetched it, costing 2 extra turns and about +15% on the long task; MCP results under 4000 chars are now forwarded verbatim.
file: `benchmarks/tool_search_vs_native/README.md`
> - **Bug: compressing small MCP results cost turns.** The Jira ticket (a few hundred
>   tokens) was compressed and lost its description, so the model called
>   `headroom_retrieve` and then re-fetched the ticket: two extra turns, about +15% on the
>   long task. MCP results under `HEADROOM_MCP_RESULT_MIN_CHARS` (default 4000) are now
>   forwarded verbatim, in both Anthropic `tool_result` blocks and OpenAI `role: "tool"`
>   messages.
file: `headroom/transforms/content_router.py`
> return max(0, int(os.environ.get("HEADROOM_MCP_RESULT_MIN_CHARS", "4000")))
limits: same benchmark as item 5 (n=3, Sonnet 5.5, fake MCP servers); "two extra turns" is stated in words.

### 8. finding: When the client re-serialized the model's last reply (stripping a leading cd and a caller field), the proxy saw diverged history and re-wrote the whole conversation to cache, 66.8K tokens on every long run; the fix replays the previously forwarded prefix and treats the client's reply as the delta.
file: `benchmarks/tool_search_vs_native/README.md`
> The history then read as diverged, Headroom forwarded the raw originals over
>   its earlier compressed messages, and the whole conversation was re-written to cache:
>   66.8K tokens on every long `hr_hot` run.
file: `headroom/cache/prefix_tracker.py`
> Every
>     earlier message still matches, and the reply itself was model output, never part
>     of a cached prefix, so the forwarded history up to the reply is still exactly what
>     the provider cached. Replay it, take the client's version of the reply, and
>     treat what follows as the delta.
limits: same benchmark as item 5 (n=3, Sonnet 5.5); observed on the long hr_hot arm.

### 9. finding: Compression ratio depends on content type: JSON arrays and build logs compressed 83.1–93.9% in about 1–2 ms, while grep results and Python source compressed 0% (passed through); totals 23,921 to 8,110 tokens, 66.1%.
file: `wiki/benchmarks.md`
> | JSON array (100 items) | 3,163 | 297 | 2,866 | **90.6%** | 1ms |
> | JSON array (500 items) | 9,526 | 1,614 | 7,912 | **83.1%** | 2ms |
> | Shell output (200 lines) | 3,238 | 469 | 2,769 | **85.5%** | 1ms |
> | Build log (200 lines) | 2,412 | 148 | 2,264 | **93.9%** | 1ms |
> | grep results (150 hits) | 2,624 | 2,624 | 0 | 0.0% | <1ms |
> | Python source (~480 lines) | 2,958 | 2,958 | 0 | 0.0% | <1ms |
> | **Total** | **23,921** | **8,110** | **15,811** | **66.1%** | **5ms** |
file: `wiki/benchmarks.md`
> Tested on Apple M-series (CPU), headroom v0.5.18. Each test runs `compress()` on realistic tool outputs.
limits: one run per content type on synthetic "realistic" tool outputs, headroom v0.5.18; latency is the SDK call only, not the proxy round-trip; no task-accuracy measurement in this table.

### 10. finding: On 100 log entries with one critical error at position 67, compression cut input from 10,144 to 1,260 tokens (87.6%) and the model still answered 4/4 questions correctly, as at baseline.
file: `wiki/benchmarks.md`
> **Test**: 100 production log entries with critical error at position 67
> **Task**: Find the error, error code, resolution, and affected count
>
> | Metric | Baseline | Headroom |
> |---|---|---|
> | Input tokens | 10,144 | 1,260 |
> | Correct answers | 4/4 | **4/4** |
> | Compression | — | **87.6%** |
limits: a single constructed example with 4 questions; model not stated.

### 11. finding: Compression left task accuracy unchanged within noise at N=100: GSM8K 0.870 vs 0.870, TruthfulQA 0.530 vs 0.560 (inside the confidence interval); SQuAD v2 97% at 19% compression, BFCL 97% at 32%.
file: `README.md`
> | GSM8K | Math | 100 | 0.870 | 0.870 | ±0.000 |
> | TruthfulQA | Factual | 100 | 0.530 | 0.560 | +0.030 |
> | SQuAD v2 | QA | 100 | — | 97% | at 19% compression |
> | BFCL | Tools | 100 | — | 97% | at 32% compression |
file: `README.md`
> At N=100 a delta of ±0.03 falls inside the confidence interval, so TruthfulQA
> shows no detectable difference rather than an improvement.
file: `headroom/evals/README.md`
> Model: `gpt-4o-mini` | Suite cost: ~$3 | Duration: ~15 min
limits: N=100 per benchmark; model gpt-4o-mini; authors state the TruthfulQA delta is within the confidence interval; BFCL scored by LLM-as-judge.

### 12. technique: Output-token savings are reported as "measured" only from a conversation-stable A/B holdout (a whole conversation stays in one arm, which also keeps the prompt cache stable); otherwise they are labelled an estimate against a learned per-stratum baseline with a confidence interval.
file: `headroom/proxy/output_savings.py`
> 2. **Measured (A/B holdout).** When a small holdout fraction of conversations
>    is left unshaped, the difference of per-stratum means between the treatment
>    and control arms is an unbiased causal estimate. This is the only number we
>    call "measured". Assignment is **conversation-stable** (a whole conversation
>    is in one arm) for two reasons that happen to align: mixing shaped and
>    unshaped turns within one conversation would (a) pollute the comparison and
>    (b) bust the prefix cache by changing the system-prompt tail mid-stream.
file: `headroom/proxy/output_savings.py`
> Reported with a propagated confidence interval and always
>    labelled an estimate, never "measured".

### 13. technique: Offline failure learning: past agent sessions are mined for a failed action followed by the action that succeeded, and the resulting corrections (paths, runtimes, commands) are written into the agent's instruction file inside a marker-delimited section replaced on each run.
file: `wiki/learn.md`
> The core innovation. Instead of cataloging failures ("Read failed 5 times"), Headroom finds what the model did to fix each failure:
file: `headroom/learn/writer.py`
> _MARKER_START = "<!-- headroom:learn:start -->"
file: `wiki/learn.md`
> Headroom manages a clearly-delimited section in each file:

### 14. idea: Admission control at the tool-call boundary (block, redirect, sandbox or externalize output before it enters context) is cheaper than compressing at the API boundary afterwards, and carries no prompt-cache-bust risk because the request is never touched.
file: `docs/context-mode-integration-analysis.md`
> | Position relative to context | **pre-context** — data never enters | **in-context** — data already entered, gets squeezed |
> | Mechanism | admission control: block, redirect, sandbox, externalize | compression: crush, cache, retrieve |
> | Touches the wire request | never | always |
file: `docs/context-mode-integration-analysis.md`
> stops that tool result from being produced at all. These are complements, not competitors — and the
> upstream position is strictly cheaper: nothing to compress, nothing to cache-invalidate, no
> token-validation fallback needed.

### 15. technique: Before tuning compression defaults, a read-only audit streams the agent's own session transcripts and sizes the addressable bytes for each candidate mechanism (repeats, subset re-reads, write-readback, stale reads, line-number prefixes, context residency, cache-death gaps).
file: `headroom/audit/reads.py`
> Measures, from REAL session data, the addressable bytes for each Read
> compression mechanism — so defaults are set from traffic, not theory.
file: `headroom/audit/reads.py`
> - **context residency** — how many assistant turns each Read stays in
>   context (the multiplier on its prefix-cache read cost; the case for
>   compress-before-cache-entry).
> - **cache-death windows** — inter-message gaps exceeding the provider
>   cache TTL (free recompression moments).

### 16. finding: Deduplicating byte-identical repeat file Reads was prototyped and removed: on real traffic such repeats were 0.1% of Read bytes.
file: `headroom/audit/reads.py`
> - **identical repeat** — a later Read byte-identical to an earlier Read of
>   the same file. (A dedup mechanism for this was prototyped and removed:
>   it measured 0.1% of Read bytes on real traffic. If this number is
file: `headroom/transforms/read_lifecycle.py`
> NOTE: a first-sight repeat-Read dedup mechanism (DEDUP_REPEAT) was
> prototyped here and removed — `headroom audit-reads` measured
> byte-identical repeats at 0.1% of Read bytes on real traffic.
limits: corpus size and agent not stated; the authors note the number may differ on other deployments' traffic.

### 17. technique: Read lifecycle: a file Read is marked stale when the file is later edited and superseded when it is re-read; both are replaced by a compact marker plus a retrieval hash, while fresh Reads are never touched.
file: `headroom/transforms/read_lifecycle.py`
> Detects stale and superseded Read tool outputs in conversation messages and
> replaces them with compact markers + CCR hashes. Fresh Reads are never touched.
file: `headroom/transforms/read_lifecycle.py`
> A Read becomes STALE when its file is subsequently edited — the content in
> context is factually wrong. A Read becomes SUPERSEDED when the same file is
> re-Read — the content is redundant. Both are provably safe to replace.

### 18. finding: In real coding-agent traffic, 75% of Read output bytes were stale or superseded: 67% stale (file edited after the Read), 12% superseded (re-read later), only 20% fresh.
file: `headroom/transforms/read_lifecycle.py`
> Real-world data shows 75% of Read output bytes fall into these two categories:
> - 67% stale (file edited after Read)
> - 12% superseded (file re-Read later)
> - Only 20% are fresh (untouched)
limits: none stated (corpus, sessions and agent not given).

### 19. finding: Simulating Read maturation over 81 real sessions: 35.5% of reads were re-reads (95% of those partial-range), 60.7% of big reads were never touched again, and next touch was fat-tailed (p50 4 turns, p90 81), which set quiesce_turns=5.
file: `headroom/audit/maturation.py`
> Findings on the development corpus (2026-06-10, 81 sessions): 35.5% of
> reads are re-reads (95% of those partial); 60.7% of big reads are never
> touched again; next-touch p50 is 4 turns — hence quiesce_turns=5.
file: `headroom/transforms/read_maturation.py`
> simulation over real traffic showed touch gaps are fat-tailed (next-touch
> p50 = 4 turns, p90 = 81) — no fixed window covers the tail. The quiesce
limits: one development corpus of 81 sessions (2026-06-10); agent is Claude Code transcripts; model not stated.

### 20. technique: Read maturation: a Read stays verbatim while its file is active (any read or edit resets the clock); after quiesce_turns quiet turns it becomes a retrieval marker, but only if it is still outside the provider-cached prefix, and the marker is replayed identically afterwards.
file: `headroom/transforms/read_maturation.py`
> A fresh Read is held verbatim while its file is active, so the model sees
> the full content the whole time it is working with the file. Once the
> file has been quiet for `quiesce_turns`, the content is replaced with a
> CCR-backed marker, if the Read is still outside the provider-cached
> (frozen) prefix.
file: `headroom/transforms/read_maturation.py`
> 2. **Replay is deterministic.** Once matured, the same marker is applied
>    on every subsequent request (state is session-scoped), so the cached
>    prefix stays byte-stable for the rest of the session.
file: `headroom/transforms/read_maturation.py`
> and the file itself remains on disk — a confused model
> re-reads at the cost of one tool call.

### 21. finding: Keeping a held Read out of the prompt cache by moving the trailing cache breakpoint in front of it backfired: in one 13-request hold the uncached tail grew from ~3.9K to ~14.6K tokens per request, to save a single cache write.
file: `headroom/transforms/read_maturation.py`
> Read. An earlier version kept the verbatim Read out of the cache instead,
> by moving the trailing breakpoint in front of it for the whole hold.
> Claude Code marks the last two messages, so that dropped its tail
> breakpoint, and every held turn re-sent the Read and everything after it
> at the full input rate (one 13-request hold grew its uncached tail from
> ~3.9K to ~14.6K tokens per request) to save a single cache write.
limits: a single observed hold of 13 requests; Claude Code client.

### 22. technique: For cache stability the proxy sorts the tools array by name and JSON Schema keys recursively, because SDKs that build tools from sets or hash-ordered dicts shuffle them per process; it does so only for pay-as-you-go traffic and when no tool carries a cache_control marker.
file: `crates/headroom-proxy/src/cache_stabilization/tool_def_normalize.rs`
> //! Many client SDKs accumulate `tools[]` from a Python `set()` or a
> //! `dict` whose iteration order is hash-randomized between processes.
> //! The proxy sees a different tool order on every restart even though
> //! the customer's source code never changed. Each shuffle busts every
> //! prompt-cache hit on the cached prefix that contains the tools
> //! definition, because cache hits require byte-identical bytes.
file: `crates/headroom-proxy/src/cache_stabilization/tool_def_normalize.rs`
> //! 1. **PAYG auth mode.** OAuth and Subscription clients are
> //!    passthrough-prefer; reordering bytes for a subscription client
> //!    can look like cache-evasion to the upstream and trigger
> //!    revocation. The caller gates with [`AuthMode::Payg`].
> //! 2. **No `cache_control` marker on any tool.** When the customer has
> //!    explicitly placed a marker on a tool object, reordering the
> //!    array shifts what is "before" their marker and silently changes
> //!    cache scope. Their intentional layout wins. See

### 23. technique: A read-only volatile-content detector warns, without rewriting, when the cached prefix contains per-request values (ISO-8601 timestamps, UUID v4s, request_id/trace_id-style fields), capped at 10 findings per request with 80-character samples.
file: `crates/headroom-proxy/src/cache_stabilization/volatile_detector.rs`
> //! Scans inbound LLM request bodies for substrings that are known to
> //! bust prompt-cache hits when they appear inside the cached prefix
> //! (system prompt, tool definitions, historical messages):
file: `crates/headroom-proxy/src/cache_stabilization/volatile_detector.rs`
> //!   1. **ISO-8601 timestamps** (`YYYY-MM-DDTHH:MM:SS...`) — almost
file: `crates/headroom-proxy/src/cache_stabilization/volatile_detector.rs`
> pub const MAX_FINDINGS_PER_REQUEST: usize = 10;
file: `crates/headroom-proxy/src/cache_stabilization/volatile_detector.rs`
> pub const SAMPLE_TRUNCATE_BYTES: usize = 80;

### 24. technique: Cache-bust drift detection: per session, hash the canonicalized system prompt, tools and first 3 messages (cache_control markers stripped); growth into the window is benign, while a settled early message that changes is logged as drift.
file: `crates/headroom-proxy/src/cache_stabilization/drift_detector.rs`
> //! - `early_messages` — per-message SHA-256 of the first 3
> //!   conversation messages (or all, if fewer than 3). Skips the
> //!   live-zone tail where mutation is expected and benign.
file: `crates/headroom-proxy/src/cache_stabilization/drift_detector.rs`
> //! dimensions. The `early_messages` comparison is prefix-aware: a
> //! conversation *growing into* the window (turn 2 appends messages
> //! after turn 1's) is append-only and benign, while a settled early
> //! message that changes or disappears busted the provider's prefix
> //! cache and is drift. **Never mutates the request body** — the

### 25. instance: A proxy in front of a model must forward unmodified bytes byte-for-byte; re-serializing JSON (changed separators, ASCII-escaped Unicode, number round-trips) makes every request miss the prompt cache. (unmeasured)
file: `REALIGNMENT/01-bug-list.md`
> - **Evidence:** httpx default encoder calls `json.dumps(body, separators=(", ", ": "), ensure_ascii=True)`. Inbound bytes use `,`/`:` and raw UTF-8 in user content; outbound bytes use `, `/`: ` and `\uXXXX` escapes. Bytes never reach upstream byte-equal to bytes that arrived.
file: `REALIGNMENT/02-architecture.md`
> For every request, the bytes sent to upstream are byte-equal (SHA-256) to the bytes received from the client, **modulo only the byte ranges that a transform explicitly modified**. No re-serialization through a `Value` type. No JSON-prettifier whitespace insertion. No `\uXXXX` ASCII escaping of UTF-8 user content.

### 26. technique: Memory deduplication at write time: memory_save stores immediately, searches for similar memories, and returns a hint naming the closest one so the agent's own model decides whether to merge; docs state duplicates above 92% similarity are removed in the background.
file: `headroom/proxy/memory_handler.py`
>         # Enriched hint: if similar memory exists, suggest merge to the LLM
file: `headroom/proxy/memory_handler.py`
>                 f"Call memory_update('{top.memory.id}', '<merged content>') to consolidate, "
>                 f"or ignore if these are distinct facts."
file: `wiki/memory.md`
> The LLM then decides whether to merge — using the user's own LLM, not a separate model. No extra cost to headroom.
>
> 4. **Background auto-dedup**: If similarity >92%, the older duplicate is automatically removed (async, non-blocking).

### 27. instance: Shared agent memory records provenance (which agent and provider saved or updated each fact) and keeps superseded facts in a version chain rather than overwriting them. (unmeasured)
file: `wiki/memory.md`
> Every memory tracks which agent created or updated it:
file: `wiki/memory.md`
> Memories evolve over time. When facts change, Headroom creates a **supersession chain** preserving history:

### 28. finding: Whether compression saves latency depends on the model's prefill speed: on JSON tool outputs it was a net latency win in 11/12 scenarios for Claude Sonnet 4.5 and 12/12 for Claude Opus, but a net loss for GPT-4o Mini (e.g. -7201ms on 5K search results).
file: `wiki/LATENCY_BENCHMARKS.md`
> 1. **Compression pays for itself in latency** for 11/12 compressing scenarios (json). For these, the LLM prefill time saved exceeds compression overhead.
file: `wiki/LATENCY_BENCHMARKS.md`
> 4. **Slower/pricier models benefit most.** Claude Opus shows a net latency win in 12/12 scenarios vs 11 for Claude Sonnet 4.5, with 0.08ms/token prefill.
file: `wiki/LATENCY_BENCHMARKS.md`
> | JSON: Search Results (5K items) | 12213 | -7201ms | +2822ms | +2822ms | +27881ms |
file: `wiki/LATENCY_BENCHMARKS.md`
> > **Note:** These benchmarks were captured on v0.3.7. Since then, v0.5.6 added parallel message compression, eliminated redundant token counting, and optimized hot-path hashing. Expect lower latency on current versions. Re-benchmarking is planned.
limits: headroom v0.3.7 on one arm64 Mac, marked as outdated by the authors; LLM time saved is computed from assumed per-token prefill rates, not measured model calls; JSON scenarios only.

### 29. finding: A query-aware extractive text compressor kept ~94% of buried SQuAD answers at 30% size versus ~36% for truncation or random selection; adding ICU segmentation for CJK raised answer retention on CMRC2018 from 34% to ~91%.
file: `CHANGELOG.md`
> On a SQuAD answer-retention eval (requires the SQuAD dev set) TextCrusher keeps ~94% of buried answers at 30% size vs ~36% for truncate/random
file: `CHANGELOG.md`
> On real CMRC2018 Chinese QA, answer-retention under compression rises from 34% to ~91%
file: `benchmarks/text_crusher_quality_eval.py`
> Part A -- SQuAD answer-retention (the strong, labeled metric): bury a real QA
> answer in a haystack of distractor paragraphs, compress to a target ratio, and
> measure whether the gold answer SURVIVES. TextCrusher (query-aware) vs truncate
> (keep-recent) vs random baselines. Mirrors kompress's published
limits: retention of the gold answer string only, no LLM answering; sample size not stated.

### 30. technique: Loop detection for learned guardrails: repeated tool calls are collapsed to a signature after stripping pagination (head -N, LIMIT, offset) and integers, counted as a loop at 3 or more repetitions, and the resulting rules are weighted by measured wasted tokens.
file: `headroom/learn/loops.py`
> 2. **Re-fetch loops** — a shell command's output is limited or truncated
>    (``grep foo | head -50``). When the limit drops what the agent needed, the
>    agent re-runs a *variant* of the same command to fetch more (``head -100``,
>    a new offset, a narrower pattern). Each call succeeds (``is_error=False``)
>    but returns insufficient output, so the loop is invisible to failure-only
>    analysis.
file: `headroom/learn/loops.py`
> DEFAULT_MIN_OCCURRENCES = 3

### 31. idea: Changes that steer which tool calls an agent makes cannot be evaluated by replaying recorded sessions, because the counterfactual calls are absent from the recordings; they need a live A/B run.
file: `benchmarks/codemode_ab.py`
> Replay benchmarks cannot measure this: steering changes which calls the model
> emits, so the counterfactual is not present in recorded sessions.

### 32. instance: Release benchmarks compare the same proxy build with optimization off and on (paired tasks, randomized arm order, identical artifact, model, agent and environment) rather than against the direct provider path, and treat provider failures as inconclusive, not pass. (unmeasured)
file: `docs/adr/0003-a1-b-release-benchmark.md`
> Comparing Headroom against a direct provider path changes more than compression
> and cannot isolate Headroom's effect.
file: `docs/adr/0003-a1-b-release-benchmark.md`
> limits. Tasks are paired, arm order is randomized, and the versioned policy sets
> repeat count and statistical decision rules.
file: `docs/adr/0004-black-box-release-benchmarks.md`
> Failures and cancellations preserve terminal evidence. A provider or
> infrastructure failure is `inconclusive`, not a candidate pass and not necessarily
> a candidate-caused failure.

### 33. technique: Array compression picks position anchors by data pattern (search results front-weighted, logs back-weighted, time series both ends) and shifts them by query words such as "latest" or "first", skipping duplicate items.
file: `crates/headroom-core/src/transforms/anchor_selector.rs`
> //! 1. **Pattern**: search results favor the front; logs favor the back;
> //!    time series want both ends; generic spreads evenly.
> //! 2. **Query keywords**: "latest" / "recent" → shift toward back;
> //!    "first" / "earliest" → shift toward front.
file: `crates/headroom-core/src/transforms/anchor_selector.rs`
>             DataPattern::SearchResults => AnchorStrategy::FrontHeavy,
>             DataPattern::Logs => AnchorStrategy::BackHeavy,

### 34. finding: Across four synthetic agent scenarios, compression cut 178,024 tokens to 104,261 (41%), ranging from 21% on code search to 57% on SRE incident debugging; protecting the last 4 messages' code changed nothing on this corpus.
file: `benchmarks/results/index_proof_table.txt`
> seed=20260902  model=gpt-5.6  tokenizer=TiktokenCounter
file: `benchmarks/results/index_proof_table.txt`
> Code search (100 results)          17,199     13,597       21%
> SRE incident debugging             55,957     24,340       57%
> Codebase exploration               58,801     33,895       42%
> GitHub issue triage                46,067     32,429       30%
> --------------------------------------------------------------
> TOTAL                             178,024    104,261       41%
limits: one seeded synthetic corpus; token counts only, no task-accuracy measurement; tokenizer for gpt-5.6.

### 35. technique: Image compression is chosen from the user's question: a trained text router picks full low-detail, preserve, crop or OCR transcode, and an image model can override it when the image has fine details.
file: `wiki/image-compression.md`
> | `full_low` | ~87% | General questions ("What is this?") |
> | `preserve` | 0% | Fine details needed ("Count the whiskers") |
> | `crop` | 50-90% | Region-specific ("What's in the corner?") |
> | `transcode` | ~99% | Text extraction ("Read the sign") |
file: `headroom/image/trained_router.py`
>             # If query says FULL_LOW but image has small details, might need PRESERVE

### 36. instance: Content handed between agents is stored once and served compressed by default, with the full original available on request. (unmeasured)
file: `wiki/shared-context.md`
> When agents hand off to each other, context gets replayed in full. SharedContext compresses what moves between agents using Headroom's compression pipeline.
file: `wiki/shared-context.md`
> Retrieve content. Returns compressed version by default, original with `full=True`.

### 37. instance: Learned per-project agent rules are written to the personal, gitignored CLAUDE.local.md by default rather than the team-shared CLAUDE.md, so machine-specific findings do not pollute shared instructions. (unmeasured)
file: `CHANGELOG.md`
> write per-project learnings to the personal, gitignored `CLAUDE.local.md` by default instead of the team-shared `CLAUDE.md`, matching Claude Code's memory convention so machine-specific paths and tool-discovery byproducts no longer pollute the shared file.

### 38. instance: Dropped scheduling background deletion of memories found similar by cosine similarity after `memory_save`, because related memories can describe distinct facts; similarity now yields only a consolidation hint, and supersession needs an explicit `memory_update` (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - **memory:** preserve semantically similar memories after `memory_save`. Cosine similarity now produces a consolidation hint only; it no longer schedules a background deletion, because related memories can describe distinct facts. Supersession remains available through the explicit `memory_update` path with a caller-supplied memory ID.
