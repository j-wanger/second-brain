---
repo: uw-syfi__TraceLab
url: https://github.com/uw-syfi/TraceLab
commit: 5c6550b0d08beff983e9159fe2575e7a2334c8c1
studied: 2026-11-16
files_read: [README.md, docs/prompt_cache_accounting.md, artifacts/prefix_cache/cache_hit_ratio/README.md, artifacts/prefix_cache/eviction_tradeoff/README.md, artifacts/prefix_cache/redundant_prefill/README.md, artifacts/prefix_cache/human_idle_cache_counterfactual/README.md, artifacts/session/session_compaction_counts/README.md, artifacts/session/session_compaction_counts/analyze.py, artifacts/session/total_input_growth/README.md, artifacts/tool_calls/tool_category_distribution/README.md, artifacts/human_in_the_loop/human_input_wait/README.md, artifacts/utils/growth.py, scripts/sanitize_round_trace.py, web/ai_infra/syfi_qa_system_prompt.md]
---
A public dataset (357K LLM rounds from 43 developers' real Claude Code and Codex sessions) plus a pipeline to collect, sanitize and analyze coding-agent traces; its per-experiment READMEs report workload measurements on prompt caching, context growth, compaction, tool use and human wait time.

## Items

### 1. finding: Prefix caching serves ~96% of prompt tokens in real coding-agent traces, but user-initiated steps hit only 82.8% (Claude) / 84.4% (Codex) versus 98.1% / 97.3% for tool-result steps.
file: `artifacts/prefix_cache/cache_hit_ratio/README.md`
> uniformly high overall: both providers serve about **96%** of prompt tokens from the prefix cache
> (Claude 95.2%, Codex 96.2%). The interesting split is by trigger — **user-initiated** steps hit
> much lower (82.8% Claude, 84.4% Codex) because human think time can stretch the idle gap past the
> eviction window, whereas **tool-result** steps stay near-perfect (98.1% / 97.3%) since they resume
> almost immediately. So the misses that remain are concentrated where the agent waits on a person,
> not on a tool.
file: `README.md`
> - 📦 **A public dataset** — 357K LLM rounds from 43 developers' real Claude/Codex sessions, pseudonymized and free to download.
limits: token-weighted rates over the released trace (357K rounds, 43 developers, Claude Code and Codex only); the human-think-time cause is the authors' interpretation, not separately tested.

### 2. finding: Simulated KV-cache eviction timeout trades hit rate for storage: 1 min to 1 h lifts hit rate 83.1% to 98.6% while storage ratio grows 0.79 to 5.21; 5 min already gives ~93.7% at R ~ 2.11; prefill amplification is 26.5x at 1 min, 9.9x at 5 min, 2.2x at 1 h.
file: `artifacts/prefix_cache/eviction_tradeoff/README.md`
> optimum as a dotted reference. The trade-off is steep then flat. For the merged trace, raising the
> timeout from **1 min to 1 h** lifts the achievable hit rate **83.1% to 98.6%** but grows the storage
> ratio **R = 0.79 to 5.21** (~6.6x more suspended KV). Most of the gain is cheap: by **5 min** the hit
> rate is already ~93.7% at `R ~ 2.11`, and the remaining push to 1 h buys ~5 more points for ~2.5x
> the storage. The bottom panel makes the waste concrete: amplification **floors at 1x** (an
> eviction-free cache prefills only fresh) and inflates as eviction tightens — merged **26.5x at 1 min**,
> 9.9x at 5 min, 2.2x at 1 h.
limits: a replay simulation over the merged released trace, not a measurement of a provider's real cache; single dataset.

### 3. finding: Only 16.0% of appended (uncached) prompt tokens are genuinely new (9.5% Claude, 28.7% Codex), a 6.3x prefill amplification over a perfect cache; user-initiated steps are 1.0% / 9.6% fresh.
file: `artifacts/prefix_cache/redundant_prefill/README.md`
> Fresh tokens are a small slice of all prefill (the paper's `tab:redundant_prefill`): only **16.0%**
> of appended tokens are genuinely new (9.5% Claude, 28.7% Codex), so the remaining ~84% is in
> principle cache-serviceable — the gap to optimal. Inverting the fresh fraction gives the **prefill
> amplification factor**, how many times more tokens are prefilled than an eviction-free perfect cache
> would need: **6.3x overall** (10.5x Claude, 3.5x Codex). The split is sharply trigger-dependent:
> **user-initiated** steps are almost entirely re-sent context (fresh is just 1.0% Claude / 9.6% Codex
> of their append — a large window resent for a short new prompt), while **tool-result** steps carry
limits: "fresh" is inferred from step-to-step context growth against the same session's previous round, not from request contents; released trace only.

### 4. finding: If user-initiated steps kept their prefix cache across human think time, their append tokens would fall 54.0% (2.70B tokens) and cost $14,333 (15.8%) less, an upper bound.
file: `artifacts/prefix_cache/human_idle_cache_counterfactual/README.md`
> thinking time, the user-initiated steps contain **5.01B** observed append tokens and **2.30B** after
> retained-cache accounting: a **2.70B-token** reduction, or **54.0%** of their observed append.
file: `artifacts/prefix_cache/human_idle_cache_counterfactual/README.md`
> estimate is **$76,556**, a **$14,333** (**15.8%**) saving over priced rounds. The split is **2.14B**
file: `artifacts/prefix_cache/human_idle_cache_counterfactual/README.md`
> cache-read rate, the resulting savings are an upper bound rather than an achievable policy
> guarantee.
limits: counterfactual estimate; stated as an upper bound, not an achievable policy; prices from pricing.json as of 2026-07; dollar saving covers priced rounds only.

### 5. finding: Human replies to coding agents have median ~86s but p90 ~15 min and p99 ~11.2h, so many user turns arrive after a short cache window has expired.
file: `artifacts/human_in_the_loop/human_input_wait/README.md`
> The wait distribution is short at the body but spans seven orders of magnitude into the tail. The
> median human reply is fast — **~86s overall** (Claude p50 120s, Codex p50 59s) — but the curve keeps
> climbing well past an hour: p90 is ~15 min overall, p99 ~11.2h, and the longest gap is a session
limits: none stated beyond the released trace's scope.

### 6. finding: Context grows on 99.59% of Claude steps and 97.18% of Codex steps, ~1.8k tokens per growing step; reductions are rare (0.34% Claude, 2.81% Codex).
file: `artifacts/session/total_input_growth/README.md`
> all steps the window grows on **99.59%** of Claude steps and **97.18%** of Codex steps — new user
> input, tool results, and output all stack onto the prior context — adding ~1.8k tokens per
> growing step. Reductions are rare and provider-shaped: for Claude the negatives are 0.34% and
> skew **major** (0.22%, real compactions), whereas Codex reduces 2.81% of the time and mostly in
limits: none stated beyond the released trace's scope.

### 7. finding: 8.8% of 8,058 sessions undergo at least one compaction; Codex 17.4% of sessions versus Claude 4.4%; 79.2% of compactions are tool-initiated (auto-compaction mid-loop).
file: `artifacts/session/session_compaction_counts/README.md`
> - Of **2,750** major reductions (≥64k drops), **2,520** (91.6%) qualify as compactions.
> - **8.8%** of the 8,058 sessions undergo at least one compaction.
> - Predominantly **tool-initiated** (79.2%, mid-loop) rather than user-initiated.
> - Far more common in **Codex** (17.4% of sessions, 1,984 events) than **Claude** (4.4%, 536).
limits: compactions are inferred structurally from token counts with default thresholds, not read from compaction events; public trace only.

### 8. technique: Detect context compaction from token counts alone: a step-to-step drop of at least 64k tokens, from at least 0.75 of the session's peak, with no rebound to 0.75 of the pre-drop level in the next 3 steps.
file: `artifacts/session/session_compaction_counts/analyze.py`
> 1. **Great reduction** -- ``total[i-1] - total[i] >= 64k`` (``--min-drop-tokens``, defaults
file: `artifacts/session/session_compaction_counts/analyze.py`
> 3. **Recovers slowly** -- the context does *not* rebound to ``--rebound-ratio`` (0.75) of the
>    pre-drop level within the next ``--rebound-steps`` (3) steps, and at least one step
file: `artifacts/session/session_compaction_counts/analyze.py`
>         if prev - cur < min_drop_tokens:  # (1) great reduction (>= major-reduction threshold)
>             continue
>         major.append(i)
>         if prev < near_max_ratio * session_max:  # (2) near the context limit
>             continue
>         following = totals[i + 1 : i + 1 + rebound_steps]
>         if not following:  # (3) need at least one step after to observe recovery
>             continue
>         if any(t >= rebound_ratio * prev for t in following):  # fast rebound -> not a compaction
>             continue
>         compaction.append(i)
file: `artifacts/utils/growth.py`
> MAJOR_REDUCTION_MIN_TOKENS = 64_000

### 9. finding: In coding-agent traces, execute-command is 73.4% of tool calls, file write/edit 10.4%, file read/search 9.3%, agent/task 1.5%, web lookup 1.0%.
file: `artifacts/tool_calls/tool_category_distribution/README.md`
> is sharply heavy-headed. Execute-command alone is 73.4% of all calls, file write/edit 10.4% and file
> read/search 9.3%; agent/task (1.5%) and web/remote/lookup (1.0%) are thin slivers, with everything
> else folded into `Other` (4.3%). So once provider-specific tool names are normalized into shared
limits: depends on the authors' normalization of provider tool names into six categories; released trace only.

### 10. finding: The previous assistant output is replayed into the next round's cache write: next cache_creation_input_tokens >= last output_tokens on 98.0% of adjacent Claude pairs (98.39% after tool_result, 94.65% after user_message).
file: `docs/prompt_cache_accounting.md`
> next.cache_creation_input_tokens >= last.output_tokens
>   overall adjacent pairs: 98.0%
>   next round starts from tool_result: 98.39%
>   next round starts from user_message: 94.65%
file: `docs/prompt_cache_accounting.md`
> - Therefore, subtracting `last.output_tokens` from
>   `input_tokens + cache_creation_input_tokens` is useful as an approximation for
>   external context growth, but it is not a strict identity.
limits: from readable raw Claude sessions; output_tokens may include hidden thinking not replayed, and raw tool logs can differ from what reaches the model, so the relation is an approximation, not an identity.

### 11. technique: Sanitize agent traces for sharing by dropping tool inputs while keeping their size, and mapping non-public executable names to stable `custom_N` labels.
file: `scripts/sanitize_round_trace.py`
>         if original in PUBLIC_EXECUTABLES or PUBLIC_EXECUTABLE_RE.fullmatch(original):
>             return original
>         mapping = self.maps.setdefault("executable", {})
>         if original not in mapping:
>             mapping[original] = f"custom_{len(mapping) + 1}"
>         return mapping[original]
file: `scripts/sanitize_round_trace.py`
>             tool.pop("input", None)
file: `README.md`
> `workdir`, `session_file`, and path-like keys, and drops `tools[].input` entirely while preserving
> `input_chars`. Before dropping command inputs, it extracts an ordered executable list, parse

### 12. instance: A data-QA agent's system prompt makes the database the source of truth and requires a tool call before any numeric answer, never answering from memory or prompt examples. (unmeasured)
file: `web/ai_infra/syfi_qa_system_prompt.md`
> The database is the source of truth. For every question about the trace data, you MUST call `run_python` before giving the final answer. Do not answer numeric data questions from memory, examples, or this prompt. Examples in this prompt are query templates, not facts.
