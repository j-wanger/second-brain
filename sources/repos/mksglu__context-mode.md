---
repo: mksglu__context-mode
url: https://github.com/mksglu/context-mode
commit: 3afa9f978a9a1dc6629fd0001c7bda403c48a6e7
studied: 2026-11-16
files_read: [README.md, BENCHMARK.md, CLAUDE.md, docs/adr/0002-tool-description-style.md, docs/adr/0003-routing-deny-reasons.md, docs/adr/0004-stats-strict-compression-formula.md, src/server.ts, src/search/flood-guard.ts, src/truncate.ts, src/session/snapshot.ts, src/store.ts, hooks/core/routing.mjs, hooks/precompact.mjs, tests/core/server.test.ts]
---
An MCP server plus host hooks for many coding agents that keeps raw tool output out of the context window (sandboxed code execution, FTS5/BM25 indexing and search), routes native tools to it, and rebuilds working state after compaction from a per-project event log.

## Items

### 1. idea: Have the model program the analysis rather than compute it: run code over the data in a sandbox and let only the printed answer enter context
file: `README.md`
> 3. **Think in Code** — The LLM should program the analysis, not compute it. Instead of reading 50 files into context to count functions, the agent writes a script that does the counting and `console.log()`s only the result. One script replaces ten tool calls and saves 100x context. This is a mandatory paradigm across all 17 supported clients, plus the OpenClaw gateway integration: stop treating the LLM as a data processor, treat it as a code generator.

### 2. technique: Execution output over 5_000 bytes with an intent is indexed into FTS5 and only matching section titles, 120-char previews and searchable terms return; over 102_400 bytes it is indexed and searched for errors
file: `src/server.ts`
> const INTENT_SEARCH_THRESHOLD = 5_000; // bytes — ~80-100 lines
> const LARGE_OUTPUT_THRESHOLD = 102_400; // 100KB — auto-index into FTS5, return pointer
file: `src/server.ts`
>   // Return ONLY titles + first-line previews — not full content
file: `src/server.ts`
>     const preview = r.content.split("\n")[0].slice(0, 120);
file: `src/server.ts`
>         if (Buffer.byteLength(output) > LARGE_OUTPUT_THRESHOLD) {
>           trackIndexed(Buffer.byteLength(output));
>           return trackResponse("ctx_execute", {
>             content: [
>               { type: "text" as const, text: `${echo}${intentSearch(output, "errors failures exceptions", isError ? `execute:${language}:error` : `execute:${language}`)}` },

### 3. finding: On 21 captured-fixture scenarios, 376 KB of raw tool output became 16.5 KB in context (96%); summarizing gave 98%, exact-chunk search 82%
file: `BENCHMARK.md`
> | Total raw data processed | 376 KB |
> | Total context consumed | 16.5 KB |
> | Overall context savings | **96%** |
file: `BENCHMARK.md`
> **Subtotal: 315 KB raw → 5.5 KB context (98% savings)**
file: `BENCHMARK.md`
> **Subtotal: 60.3 KB raw → 11.0 KB context (82% savings)**
file: `BENCHMARK.md`
> | Total scenarios | 21 |
limits: bytes only, no task-success measure; fixtures captured from real tool invocations; summaries lose detail (the doc itself calls a summarized React doc "useless for coding").

### 4. finding: Wording "blocked" in a redirect deny reason made Opus 4.6 capitulate 6/6 vs 0/6 with "redirected"; heavy framing kept ctx_purge parameter fidelity 5/5 vs 3/5 on small models
file: `docs/adr/0002-tool-description-style.md`
> - PR #654's `"blocked"` → `"redirected"` wording fix is genuinely
>   corrective on Opus 4.6 (6/6 → 0/6 capitulation on the stress probe),
>   invisible on Sonnet (6/6 capitulate either way), and mildly regressive
>   on Haiku without a paired imperative.
file: `docs/adr/0002-tool-description-style.md`
> - Heavy framing **improves** parameter fidelity on small models for
>   complex-contract tools (`ctx_purge` Probe 4: 5/5 vs 3/5). The
>   intuition that "softer == safer" is wrong for at least one tool, so
>   rewrites cannot be one-size-fits-all and **must be probe-gated**.
file: `docs/adr/0003-routing-deny-reasons.md`
> already documented this — the NOT-parenthetical regressed Haiku
> capitulation rate from 0/6 → 2/6 vs the original "blocked" wording.
file: `docs/adr/0002-tool-description-style.md`
> A full audit (see `TOOL-DESCRIPTIONS-AUDIT.md`) ran 38 A/B trials across
> 6 empirical probes on Haiku and Sonnet against the current descriptions
limits: 38 A/B trials across 6 probes on Haiku and Sonnet; 6 trials per stress-probe cell; the audit file it cites is not in the repo; the repo's own CLAUDE.md still uses "BLOCKED — do NOT attempt", which the ADR assigns to the system-prompt layer.

### 5. technique: Tool descriptions follow a fixed WHEN / WHEN NOT / RETURNS / EXAMPLE structure with forbidden tokens, enforced by a static contract test on every commit
file: `tests/core/server.test.ts`
> // Static contract test that scans every server.registerTool() block in
> // src/server.ts and asserts the tool description meets the style policy
> // codified in docs/adr/0002-tool-description-style.md.
file: `docs/adr/0002-tool-description-style.md`
> ```text
> <1-line headline, <= 120 chars, imperative-positive>
>
> WHEN:
>   - <bulleted positive trigger conditions>
>
> WHEN NOT:
>   - <bulleted positive disambiguation from sibling tools>
>
> RETURNS:
>   <what the agent sees back, 1-3 lines>
>
> EXAMPLE: <one canonical call with realistic params>
> ```

### 6. technique: Hook deny reasons split redirects (name the alternative tool, affirm its capability, give a retry hint) from security denials ("Blocked by security policy" plus the pattern); redirects pass through when MCP tools aren't ready
file: `hooks/core/routing.mjs`
>       reason: `context-mode: WebFetch redirected. Call ${t("ctx_fetch_and_index")}(url: "${url}", source: "...") to fetch + index the page, then ${t("ctx_search")}(queries: [...]) to query the indexed content — the raw page bytes stay in storage instead of entering your conversation. Or call ${t("ctx_execute")}(language, code) when you want to derive your answer in one round trip (parse, extract, count) without persisting the response. Both have full network access. Retry the same call on a transient DNS error (EAI_AGAIN, ETIMEDOUT, ENETUNREACH).`,
file: `hooks/core/routing.mjs`
>           return { action: "deny", reason: `Blocked by security policy: shell code matches deny pattern ${result.matchedPattern}` };
file: `hooks/core/routing.mjs`
> function mcpRedirect(result, mcpToolsAvailable = true) {
>   if (!mcpToolsAvailable) return null;
>   if (!isMCPReady()) return null;
>   return result;
> }

### 7. technique: Search flood guard keyed per agent context: after 3 calls in a 60 s window results drop to 1 per query, after 8 calls search is refused, so parallel subagents don't share one budget
file: `src/server.ts`
> const SEARCH_WINDOW_MS = readPositiveEnv("CONTEXT_MODE_SEARCH_WINDOW_MS", 60_000);
> const SEARCH_MAX_RESULTS_AFTER = readPositiveEnv("CONTEXT_MODE_SEARCH_MAX_RESULTS_AFTER", 3); // after N calls: 1 result per query
> const SEARCH_BLOCK_AFTER = readPositiveEnv("CONTEXT_MODE_SEARCH_BLOCK_AFTER", 8); // after N calls: refuse, demand batching
file: `src/search/flood-guard.ts`
>  * Issue #769: a parallel multi-agent fan-out (Claude Code Task/Workflow)
>  * runs N subagents concurrently against the SAME per-session MCP server
>  * process. With a single global counter their independent calls are summed
>  * into one budget, so legitimate fan-out ("10 agents x 2 calls") trips the
>  * guard that was only ever meant to catch ONE actor spamming.

### 8. technique: Before compaction, session events are turned into a resume snapshot that is a table of contents: per-section summary plus a runnable search call, with full data kept in SessionDB
file: `src/session/snapshot.ts`
>  * The output XML is injected into the LLM's context after a compact event to
>  * restore session awareness. Instead of truncated inline data, each section
>  * contains a natural summary plus a runnable search tool call that retrieves
>  * full details from the indexed knowledge base on demand.
file: `hooks/precompact.mjs`
>       const snapshot = buildResumeSnapshot(events, {
>         compactCount: (stats?.compact_count ?? 0) + 1,

### 9. technique: A pre-tool hook appends the routing block to every subagent prompt (with a ToolSearch bootstrap for deferred tools) and upgrades Bash-only subagents to general-purpose
file: `hooks/core/routing.mjs`
>     const updatedInput =
>       subagentType === "Bash"
>         ? { ...toolInput, [fieldName]: prompt + subagentBlock, subagent_type: "general-purpose" }
>         : { ...toolInput, [fieldName]: prompt + subagentBlock };
file: `hooks/core/routing.mjs`
>     // Claude Code surfaces ctx_* as DEFERRED tools (schemas loaded via ToolSearch).
>     // Without a bootstrap step the subagent is told to use ctx_* tools it cannot yet
>     // invoke and stalls (see #724).

### 10. finding: Counting hook-captured bytes on both sides of the savings ratio showed 56%; counting only bytes that would have entered context showed 95.4%, with 496 duplicate CLAUDE.md copies inflating storage
file: `docs/adr/0004-stats-strict-compression-formula.md`
> | % kept out | 0% (identity) | 56% (SLICE B incidental) | **95.4%** |
file: `docs/adr/0004-stats-strict-compression-formula.md`
> - `eventDataBytes` = 2,136 KB (84% of which is **496 duplicate copies of the
>   same CLAUDE.md** captured by SessionStart hooks across resume cycles —
>   schema's `data_hash` dedup column is populated but unused by the formula)
limits: one reporter's machine; a change of metric definition, not of behaviour.

### 11. finding: README claims hooks-enforced routing saves ~98% vs ~60% with instruction files alone, since instructions guide but cannot block
file: `README.md`
> Hooks intercept tool calls programmatically — they can block dangerous commands and redirect them to the sandbox before execution. Instruction files guide the model via prompt instructions but cannot block anything. **Always enable hooks where supported.**
file: `README.md`
> | Claude Code | Yes (auto) | [`CLAUDE.md`](configs/claude-code/CLAUDE.md) | **~98% saved** | ~60% saved |
limits: none stated (no setup, sample or method given for the ~98% / ~60% figures).
