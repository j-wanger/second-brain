---
repo: headroomlabs-ai__headroom
url: https://github.com/headroomlabs-ai/headroom
commit: 038af599e1a3c5e7e6b3047781aaf9ba2bbbf8bd
studied: 2026-11-16
files_read: [README.md, wiki/benchmarks.md, wiki/ccr.md, wiki/LIMITATIONS.md, wiki/learn.md, REALIGNMENT/00-overview.md, REALIGNMENT/04-phase-B-live-zone.md, benchmarks/tool_search_vs_native/README.md, headroom/evals/README.md, headroom/transforms/content_router.py, headroom/cache/prefix_tracker.py, headroom/config.py, headroom/proxy/output_savings.py, headroom/learn/writer.py, crates/headroom-core/src/transforms/smart_crusher/config.rs, crates/headroom-core/src/transforms/smart_crusher/crushers.rs]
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
