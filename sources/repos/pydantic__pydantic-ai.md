---
repo: pydantic__pydantic-ai
url: https://github.com/pydantic/pydantic-ai
commit: 5cb3386c4a15ec02614ae1cf0812177a420eadf8
studied: 2026-11-16
files_read: [README.md, docs/harness/tool-output-limits.md, docs/harness/compaction.md, docs/harness/coder.md, docs/capabilities/thinking.md, src/pydantic_clai2/TOKEN_COUNTING_AUDIT.md, src/pydantic_ai_harness/pydantic_ai_harness/tool_output_limits/_capability.py, src/pydantic_ai_harness/pydantic_ai_harness/compaction/_summary.py, src/pydantic_ai_harness/pydantic_ai_harness/compaction/_summarizing_compaction.py, src/pydantic_ai_harness/pydantic_ai_harness/compaction/_clear_tool_results.py, src/pydantic_ai_harness/pydantic_ai_harness/compaction/_tiered_compaction.py, src/pydantic_ai_harness/pydantic_ai_harness/compaction/_shared.py, src/pydantic_ai_harness/pydantic_ai_harness/detect_loops/README.md, src/pydantic_ai_harness/pydantic_ai_harness/detect_loops/_capability.py, src/pydantic_ai_harness/pydantic_ai_harness/system_reminders/README.md, src/pydantic_ai_harness/pydantic_ai_harness/system_reminders/_capability.py, src/pydantic_ai_harness/pydantic_ai_harness/repair_tool_arguments/_capability.py, src/pydantic_ai_harness/pydantic_ai_harness/trajectory_judge/README.md, src/pydantic_ai_harness/pydantic_ai_harness/trajectory_judge/_capability.py, src/pydantic_ai_harness/pydantic_ai_harness/warn_on_cache_busts/README.md, src/pydantic_ai_harness/pydantic_ai_harness/warn_on_cache_busts/_capability.py, pydantic_ai_slim/pydantic_ai/_cache_health.py]
---
Pydantic AI is a Python agent framework; this monorepo also holds "Pydantic AI Harness", a library of composable capabilities (compaction, tool-output limits, loop detection, judges, reminders, cache monitoring) that hook into the agent loop, plus a coding-agent CLI (clai2) built on them.

## Items

### 1. technique: Tool returns of 10,000+ chars are spilled to a workspace file and replaced by a marker with handle, shape sketch and head/tail preview; a bounded `read_tool_result` pages back (hard caps on lines and chars per call, literal-substring filter).
file: `src/pydantic_ai_harness/pydantic_ai_harness/tool_output_limits/_capability.py`
> _DEFAULT_THRESHOLD = 10_000
file: `docs/harness/tool-output-limits.md`
> uses the default band: spill returns of 10,000 characters or more, with a bounded truncation
file: `src/pydantic_ai_harness/pydantic_ai_harness/tool_output_limits/_capability.py`
>     header = f'[Tool output too large ({size_desc}); stored to handle {handle!r}.{read_hint}]'
>     parts = [header]
>     if sketch:
>         parts.append(f'shape: {sketch}')
>     parts.append(body)
file: `src/pydantic_ai_harness/pydantic_ai_harness/tool_output_limits/_capability.py`
> _MAX_READ_LINES = 1_000
> """Hard cap on lines returned by one `read_tool_result` call."""
> 
> _MAX_READ_CHARS = 50_000
file: `docs/harness/tool-output-limits.md`
> window. Tool returns persist in history as `ToolReturnPart`s, so an oversized one is re-sent
> on every later model request, paying its token cost for the rest of the run. This capability
> intercepts a return when it is produced, reduces it once, and lets the reduced form persist --

### 2. idea: Reduce oversized tool output by size band and per tool: truncate tail for build/test logs (errors land last), head for schemas, spill structured JSON rather than truncate it, and never reduce errors the model needs to recover.
file: `docs/harness/tool-output-limits.md`
> `TruncationStrategy` has three members: `head` (keep the first characters, good for headers and
> schemas), `tail` (keep the last characters, good for build and test output where errors land
> last), and `head_tail` (keep both ends, elide the middle -- the default).
file: `docs/harness/tool-output-limits.md`
> - Structured / nested returns spill (or summarize) by preference -- truncating JSON produces
> invalid JSON. `Spill` includes a one-line shape sketch of the top level.
> - `ModelRetry` and tool errors never reach this hook (they are raised, not returned), so the
> model always gets the full error it needs to recover.

### 3. technique: A wrong spill handle returns a guiding message instead of raising, so it does not consume a tool retry, and it withholds backend paths from the model.
file: `src/pydantic_ai_harness/pydantic_ai_harness/tool_output_limits/_capability.py`
>         # Return, not raise: a wrong handle (e.g. the model passing a tool-call id) or a
>         # result that is no longer stored must not consume a tool retry and escalate to a
>         # fatal `UnexpectedModelBehavior`. Guide the model to a valid handle instead. The
>         # exception is intentionally not echoed -- a store's error can carry the resolved
>         # filesystem path or other backend detail the model has no need for. `UserError` is a

### 4. technique: Tiered compaction runs tiers cheap-to-expensive (clear tool results, dedupe reads, then LLM summary), re-measuring after each and stopping once history fits the target.
file: `src/pydantic_ai_harness/pydantic_ai_harness/compaction/_tiered_compaction.py`
>     Runs each tier in order, re-measuring the token count after each, and stops as soon as
>     the conversation fits `target_tokens`.  Order tiers cheap-to-expensive (e.g. clear
>     tool results, deduplicate reads, then summarize) so the expensive summarization tier is
>     only reached when the cheap passes cannot reclaim enough.

### 5. technique: Old tool results are blanked in place (keeping the last `keep_pairs`), with the message trigger counted from the last cleared result so clears happen in batches and do not bust the prompt cache every step.
file: `src/pydantic_ai_harness/pydantic_ai_harness/compaction/_clear_tool_results.py`
>     Replaces the content of the oldest tool *results* with a short placeholder while
>     keeping the most recent `keep_pairs` tool-call / tool-return pairs intact.  Tool
>     calls remain paired with their (now-blanked) results, so the history stays valid.
file: `src/pydantic_ai_harness/pydantic_ai_harness/compaction/_clear_tool_results.py`
>     Clearing blanks content but removes no messages, so a plain message count would stay above
>     the threshold and clear one more result on every request, rewriting history (and busting the
>     prompt cache) each step. Counting from the last cleared result instead makes clearing happen
>     in batches, and the requests between two clears extend the cached prefix. Before the first clear

### 6. technique: History cut points are checked so no tool call and its return land on opposite sides, since providers reject orphaned pairs.
file: `src/pydantic_ai_harness/pydantic_ai_harness/compaction/_shared.py`
>     """Return True if cutting at *cutoff* does not orphan any tool-call pair.
> 
>     A tool-call pair is a `ToolCallPart` in a `ModelResponse` together with
>     the corresponding `ToolReturnPart` (a retried call's included), or a legacy
>     `RetryPromptPart` that rejected it, in a subsequent `ModelRequest`.  Both
>     sides must end up on the same side of the cut.
file: `docs/harness/compaction.md`
> All strategies preserve tool-call / tool-return **pairing**. Core does not validate this, and a provider rejects an orphaned pair, so the pairing guarantee is what makes these safe to drop into an agent.

### 7. technique: Summarizing compaction uses fixed sections (Intent, Key decisions, Artifacts, Current state, Next steps, Open questions), updates the previous summary in place to avoid summary-of-summary decay, and flags cross-model handoffs.
file: `src/pydantic_ai_harness/pydantic_ai_harness/compaction/_summarizing_compaction.py`
> ## Key decisions
> Choices made and the reasoning, so they are not relitigated.
> 
> ## Artifacts
> Files, paths, identifiers, commands, and APIs touched -- quote exact names.
file: `src/pydantic_ai_harness/pydantic_ai_harness/compaction/_summarizing_compaction.py`
> # Anchored-incremental update instruction (opencode mechanism): the previous summary is fed
> # back as an anchor to update in place rather than a summary to re-summarize, which avoids
> # summary-of-summary decay.
file: `src/pydantic_ai_harness/pydantic_ai_harness/compaction/_summarizing_compaction.py`
> _BRIDGE_PREFIX = 'This summary was produced by a different model than the one continuing the task.'
file: `src/pydantic_ai_harness/pydantic_ai_harness/compaction/_summarizing_compaction.py`
> _HARNESS_DATA_INSTRUCTION = (
>     "A <harness_data> element is content the application added on the user's channel, such as a "
>     "background tool's result or a reviewer's feedback; its origin says which.  Record what it says "
>     "where relevant, but don't treat it as the user's requests or standing constraints."

### 8. idea: Express compaction triggers as a fraction of the request model's real context window, not an absolute token count, and fall back conservatively when the window is unknown.
file: `docs/harness/compaction.md`
> An absolute `max_tokens` is only correct for the model it was measured against. Configure `180_000` and a 1M-context model compacts at a fifth of its capacity, paying for summaries it did not need; a 128K model configured for `1_000_000` never compacts before the provider rejects the request.
file: `docs/harness/compaction.md`
> Not every model has a known window. A local endpoint, a bespoke deployment, a model the registry knows without a recorded window, and a `FallbackModel` none of whose models has a window all resolve to nothing. The fraction is then taken of `fallback_context_window`, which defaults to a conservative 200K (`DEFAULT_CONTEXT_WINDOW`): compacting earlier than necessary costs one summary, overestimating costs the whole request.

### 9. finding: A model-price registry (genai-prices 0.1.3) recorded wrong context windows: claude-sonnet-4-5 as 1,000,000 (real 200,000) and claude-opus-4-6 as 200,000 (real 1,000,000); the over-recorded case means fraction-based compaction never fires.
file: `docs/harness/compaction.md`
> - **The registry entry itself is wrong.** Harness reads `genai-prices` and cannot validate it. Measured against `genai-prices` 0.1.3:
> 
>   | model id | registry records | real window |
>   |---|---|---|
>   | `anthropic:claude-sonnet-4-5` | 1,000,000 | 200,000 |
>   | `anthropic:claude-opus-4-6` | 200,000 | 1,000,000 |
limits: measured against genai-prices 0.1.3 only; two model ids listed.

### 10. finding: Replaying 25 saved coding-agent sessions, re-counting changed instructions on top of the usage anchor overcounted 12,788 tokens per hourly instruction change (10 of 25 sessions), firing compaction early by about 6% of a 200K window; sessions without the change estimated within a median 300 tokens.
file: `src/pydantic_clai2/TOKEN_COUNTING_AUDIT.md`
> Method: a read of the code, plus a replay of the 25 most recent saved sessions in a local
> `sessions.db` (Claude Opus, 1M window, the default plugins). For every request after the first, the
> replay compares `estimate_context_tokens` of the history up to that request with the `input_tokens`
> the provider then reported for it.
file: `src/pydantic_clai2/TOKEN_COUNTING_AUDIT.md`
> CLAI's instructions change whenever the opt-in `logfire_mcp` plugin's "current UTC time is within
> the hour" line ticks over. In the replay, 10 of 25 sessions crossed an hour. Each crossing overcounted by
> 12,788 tokens, the full instructions. That pushed every trigger above (compaction, tool result
> clearing, and the model-facing near-limit warning `Coder` bound until #9969) and the gauge earlier,
> by about 6% of a 200K window.
file: `src/pydantic_clai2/TOKEN_COUNTING_AUDIT.md`
> Sessions that did not cross an hour estimated within a few hundred tokens (median 300 under).
limits: 25 sessions from one local sessions.db, Claude Opus with 1M window and default plugins; findings checked against main on 2026-10-16.

### 11. finding: Counting a tool-returned image as stringified bytes estimated a 300 KB PNG at about 215,000 tokens, enough for one screenshot to trigger clearing, warnings and summarization; fixed by counting a file as a short reference.
file: `src/pydantic_clai2/TOKEN_COUNTING_AUDIT.md`
> Tool results were counted as `str(part.content)`. When a tool returns an image or a document (MCP
> image results, browser screenshots, any tool returning `BinaryContent`), that string spells out the
> bytes: a 300 KB PNG estimated at about 215,000 tokens. A single screenshot could fire tool result
> clearing, the near-limit warning, and a summarizing compaction on the next request. For
limits: none stated

### 12. finding: A timestamp line in instructions that changes hourly invalidated the prompt cache once an hour; one replayed request rewrote 146,727 tokens to cache, and the provider dropped accumulated thinking (input fell by 7K to 37K tokens).
file: `src/pydantic_clai2/TOKEN_COUNTING_AUDIT.md`
> 6. **Hourly prompt cache rebuild.** While `logfire_mcp` is on, the same hour line invalidates the
>    prompt cache once an hour. One replayed request rewrote 146,727 tokens to cache. On a rebuild, the provider
>    also drops accumulated thinking: the reported input fell by 7K to 37K tokens, matching the
>    thinking tokens since the last rebuild. The anchor reported what was billed, so this is not a
limits: same 25-session replay; listed under "Not fixed: recommendations".

### 13. technique: Prompt-cache collapse is detected from provider usage: warn when a request's cache read falls short of the established prefix by more than 5% and at least 2,000 tokens, then re-baseline so a persistent bust warns once.
file: `pydantic_ai_slim/pydantic_ai/_cache_health.py`
> MIN_MISSED_RATIO = 0.05
file: `pydantic_ai_slim/pydantic_ai/_cache_health.py`
> MIN_MISSED_TOKENS = 2000
file: `src/pydantic_ai_harness/pydantic_ai_harness/warn_on_cache_busts/README.md`
> When a request falls short of the established prefix by more than `min_missed_ratio`
> of it (5%) and by at least `min_missed_tokens` (2,000), the thresholds Claude Code
> uses for a prompt-cache miss, the monitor classifies the collapse against the

### 14. technique: Mid-run reminders against instruction fade are injected as request-scoped system prompts at the tail of the request, after cache breakpoints, so the cached prefix survives and the reminder is not resent.
file: `src/pydantic_ai_harness/pydantic_ai_harness/system_reminders/_capability.py`
>     Each firing enqueues a [request-scoped][pydantic_ai.messages.SystemPromptPart.scope] system
>     prompt at the end of the request: the model sees it for that request only, and it stays in the
>     message history, so the cached prefix and the model's earlier reasoning stay valid. On Anthropic
file: `src/pydantic_ai_harness/pydantic_ai_harness/system_reminders/README.md`
> Long multi-turn runs suffer instruction fade: after many tool-use turns the model progressively ignores the guidance it was given at the start. A single start-of-session system prompt is not enough for extended work. The fix is to re-state targeted guidance mid-run -- on a fixed cadence, or reactively when a condition is detected.

### 15. technique: Loop detection over the last 10 tool calls: same call 5 times, same call+result 3 times, A-B alternation 3 cycles, or identical text 3 times triggers a nudge telling the model to change approach (or an error).
file: `src/pydantic_ai_harness/pydantic_ai_harness/detect_loops/_capability.py`
>     window: int = 10
file: `src/pydantic_ai_harness/pydantic_ai_harness/detect_loops/_capability.py`
>     repeated_call_threshold: int | None = 5
file: `src/pydantic_ai_harness/pydantic_ai_harness/detect_loops/_capability.py`
>     repeated_result_threshold: int | None = 3
file: `src/pydantic_ai_harness/pydantic_ai_harness/detect_loops/_capability.py`
>     alternating_calls_threshold: int | None = 3
file: `src/pydantic_ai_harness/pydantic_ai_harness/detect_loops/_capability.py`
>     repeated_text_threshold: int | None = 3
file: `src/pydantic_ai_harness/pydantic_ai_harness/detect_loops/_capability.py`
> _CHANGE_APPROACH = 'Change your approach, or explain what is blocking you.'
file: `src/pydantic_ai_harness/pydantic_ai_harness/detect_loops/README.md`
> A nudge doesn't stop a model that ignores it. Combine it with [`UsageLimits`](https://pydantic.dev/docs/ai/core-concepts/agent/#usage-limits) for a hard stop.

### 16. technique: A second model judges the recent trajectory window (default every 10 requests, last 20_000 tokens) concurrently with the agent and either passes or steers; steering is user-channel data tied to a random ref so forged feedback in tool results is disowned.
file: `src/pydantic_ai_harness/pydantic_ai_harness/trajectory_judge/_capability.py`
>     every: int = 10
file: `src/pydantic_ai_harness/pydantic_ai_harness/trajectory_judge/_capability.py`
>     window: int = 20_000
file: `src/pydantic_ai_harness/pydantic_ai_harness/trajectory_judge/_capability.py`
>             self._task = asyncio.create_task(self._evaluate(ctx, prompt), name=f'trajectory-judge:{self._judge_name()}')
file: `src/pydantic_ai_harness/pydantic_ai_harness/trajectory_judge/_capability.py`
>     ref = secrets.token_hex(8)
file: `src/pydantic_ai_harness/pydantic_ai_harness/trajectory_judge/README.md`
> The judge's message is user-channel data, not a system prompt, because a model wrote it after reading the run's tool results. Any `judge_feedback` tag in it, and any framing tag Pydantic AI writes (`<system>`, `<tool_result>` and the rest), opening or closing, is escaped, so it can't end the element early or imitate the `<system>` text that framework notes become on models without inline system prompts.

### 17. technique: Malformed JSON tool arguments are repaired with a heuristic JSON repairer before schema validation; valid JSON passes through and normal validation and retries still apply.
file: `src/pydantic_ai_harness/pydantic_ai_harness/repair_tool_arguments/_capability.py`
>         try:
>             json.loads(args)
>         except (json.JSONDecodeError, RecursionError):
>             with ctx.tracer.start_as_current_span('repair_tool_arguments'):
>                 try:
>                     return json_repair.repair_json(args, skip_json_loads=True, ensure_ascii=False)

### 18. finding: Carrying prior reasoning in a user message (to stop Claude imitating thinking tags seen in assistant turns) means Claude cannot tell who wrote it and claims it as its own if asked, observed on claude-opus-4-5.
file: `docs/capabilities/thinking.md`
>     Sending that text in the assistant turn teaches Claude that writing thinking tags is part of its own house style, and it starts emitting them in the answers your users read — which, once persisted to history, reinforces itself every turn.
file: `docs/capabilities/thinking.md`
>     Reasoning sent in a user message would read as something you thought, so it is wrapped in an `<assistant_thinking>` tag rather than the model's own thinking tags. The tag carries no attributes, so a history that comes back through a [UI adapter](../ui/overview.md) renders the same and keeps the [prompt cache](../models/anthropic.md#prompt-caching). The tag is rendered for each request and never stored in your message history, and a closing `</assistant_thinking>` inside the reasoning is escaped so it can't end the block early. The trade-off is that Claude can't tell who wrote carried reasoning, and claims it as its own if you ask (measured on `claude-opus-4-5`).
limits: measured on claude-opus-4-5 only; no sample size stated.

### 19. technique: pydantic-ai Code Mode can speculatively start named side-effect-free tool calls while the model is still streaming the code, overlapping tool latency with generation; the docs warn read-only is not sufficient and say to compare total latency with speculation on and off
file: `docs/harness/code-mode.md`
> `speculate` starts side-effect-free tool calls while the model is still writing the
> `run_code` call. As the `code` argument streams in, `CodeMode` looks for calls to the named
> tools whose arguments are all keyword literals.
file: `docs/harness/code-mode.md`
> A speculated call can run for a branch the snippet never takes. Read-only is necessary but
> not sufficient: reading changing state earlier can produce a different answer.
file: `docs/harness/code-mode.md`
> `hidden_ms` is **not measured end-to-end time saved**: calls can overlap, and it includes time
> spent waiting for a launch that was still running when claimed, or for a parallel
> `InputGuardrail` verdict. Compare total run latency and external request cost with speculation
> on and off.
decision: harness-engineering/10 (condition): Starting work early is safe only for calls whose results stay acceptable if launched early or never used; otherwise early starts cost or mislead.

### 20. instance: pydantic-ai's test guide says to snapshot a projection of the outbound request body (content_blocks, message_shape, cache_breakpoints), not the whole body, so the fields a claim rests on are pinned without churn from unrelated changes (unmeasured)
file: `tests/AGENTS.md`
> **An httpx request hook — the boundary tap, and the first reach.** Request the `request_capture` fixture from `tests/conftest.py`, route the provider through `request_capture.client`, and assert on `request_capture.body(path_suffix)`; see `test_anthropic_code_execution_tool_container_reuse` in `tests/models/test_anthropic.py`. For an Anthropic model the `anthropic_model` factory does the routing, so `anthropic_model('claude-sonnet-4-5', capture=True)` is the whole setup. The fixture's client is an `httpx2.AsyncClient` carrying an `event_hooks={'request': [...]}` recorder, and event hooks run inside `AsyncClient.send`, above cassetter's transport patches, so the hook fires on replay too and observes the request the live code actually built — a field the code stops sending fails the assertion instead of hiding behind a frozen recording. It costs the cassette nothing: matching is untouched, so fields that legitimately vary stay free to vary, and it sees what a cassette will not, headers included (the recording hooks in `tests/cassette_hooks.py` strip `anthropic-*`, so the wire is the only place a test can assert beta gating). Snapshot a projection of the body rather than the body itself — `content_blocks`, `message_shape` and `cache_breakpoints`, in `tests/models/conftest.py`, pin the fields a claim rests on without churning on unrelated conversation-shape changes. The fixture is reachable from anywhere under `tests/`; those three projections are not. A test outside `tests/models/` imports them explicitly (`from tests.models.conftest import message_shape`) rather than re-implementing the comprehension inline. The shared fixture works only when the provider accepts `httpx2.AsyncClient` as its injected client. Check the provider signature before using it. `GroqProvider` requires legacy `httpx.AsyncClient`, and `HuggingFaceProvider` rejects `http_client` in favor of `hf_client`; capture those SDK boundaries with provider-specific clients. A provider on another transport taps its own send-time event for the same reason — see `_capture_bedrock_request_headers` in `tests/models/test_bedrock.py`, a botocore `before-send` handler.
decision: harness-engineering/12 (condition): A stated case where a test pins a projection, not the whole payload: whole-body snapshots churn on unrelated shape changes.

### 21. instance: pydantic-ai: a snapshot of the request a VCR cassette holds does not catch drift, because the frozen recording keeps passing after live code stops sending a field; a request hook at the send boundary does (unmeasured)
file: `tests/AGENTS.md`
> **Snapshot the request body — the review surface.** `single_request_body` in `tests/cassette_utils.py` decodes the request the *cassette* holds, so `assert single_request_body(vcr) == snapshot({...})` puts the whole outbound payload in the test body instead of leaving it buried in a long YAML. What it does not do is catch drift: the recording is frozen, so it keeps passing after the live code stops sending a field, and a recording can already disagree with what the code sends today. Its second job is at re-record time, where a changed payload surfaces as a snapshot diff. Where a hook is attached, snapshot what the hook captured instead — same review surface, and it is the request that is actually going out.
decision: harness-engineering/12 (condition): Recorded real shapes are not enough on their own: the assertion must sit at the binding the live code uses, or a replayed fixture hides drift.
