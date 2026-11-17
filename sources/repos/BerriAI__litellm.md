---
repo: BerriAI__litellm
url: https://github.com/BerriAI/litellm
commit: 1cc7da6274b861e5841c4ddbabf68c2ac8fcf002
studied: 2026-11-16
files_read: [AGENTS.md, litellm/proxy/hooks/mcp_semantic_filter/ARCHITECTURE.md, litellm/proxy/hooks/mcp_semantic_filter/hook.py, litellm/proxy/mcp_server/semantic_tool_filter.py, litellm/router_strategy/complexity_router/README.md, litellm/router_strategy/complexity_router/stall_detector.py, litellm/router_strategy/complexity_router/context_compaction.py, litellm/router_strategy/complexity_router/config.py, litellm/router_strategy/complexity_router/complexity_router.py, litellm/router_strategy/complexity_router/capability_classifier.py, litellm/router_strategy/complexity_router/evals/eval_complexity_router.py, litellm/router_strategy/adaptive_router/README.md, litellm/router_strategy/adaptive_router/signals.py, litellm/proxy/guardrails/guardrail_hooks/litellm_content_filter/guardrail_benchmarks/results/BENCHMARKS.md, litellm/proxy/guardrails/guardrail_hooks/litellm_content_filter/guardrail_benchmarks/results/claims_system_override_cf.json, litellm/integrations/websearch_interception/ARCHITECTURE.md]
---
An LLM gateway/SDK that puts many model providers behind one API, with a proxy that adds routing, MCP tool gateway, guardrails, cost tracking and context management in front of agent clients such as Claude Code and Codex.

## Items

### 1. technique: Proxy embeds MCP tool name+description and forwards only the top-K (default 10, threshold 0.3) most similar to the last user message; on no match it passes all tools.
file: `litellm/proxy/hooks/mcp_semantic_filter/ARCHITECTURE.md`
> When multiple MCP servers are connected, the proxy may expose hundreds of tools. Sending all tools in every request wastes context window tokens and increases cost. The semantic filter keeps only the top-K most relevant tools based on embedding similarity.
file: `litellm/proxy/mcp_server/semantic_tool_filter.py`
>         top_k: int = 10,
>         similarity_threshold: float = 0.3,
file: `litellm/proxy/mcp_server/semantic_tool_filter.py`
>             if not matched_tool_names:
>                 return available_tools

Code differs from the doc's "fails gracefully" claim in one case: if the embedding model overflows its own context window, the request is blocked rather than silently passing all tools.
file: `litellm/proxy/mcp_server/semantic_tool_filter.py`
>             f"The request was blocked instead of silently passing all tools through. "

### 2. technique: Stall detection escalates an agent to a stronger model when the newest tool call repeats or errors at least N times (example 3) in the last W calls (example 6); anchoring on the newest call avoids escalating recovered tasks.
file: `litellm/router_strategy/complexity_router/README.md`
>         stall_escalation_window: 6
>         stall_escalation_repeat_threshold: 3
file: `litellm/router_strategy/complexity_router/stall_detector.py`
>     newest: Final = recent[0]
>     repeats: Final = sum(1 for event in recent if event.signature == newest.signature)
>     if repeats >= repeat_threshold:
>         return True
>     if not newest.is_error:
>         return False
>     return sum(1 for event in recent if event.is_error) >= repeat_threshold
file: `litellm/router_strategy/complexity_router/stall_detector.py`
> Reads the assistant's own recent tool calls, which every agentic client resends on each
> turn, and reports whether the task currently looks stuck. No LLM call and no stored state:
> the same window is rescanned per classified turn, so the verdict follows the conversation
> rather than latching.

### 3. technique: Compaction triggers above window x 0.9 minus output allowance; it summarizes only closed older history before the latest real user turn, keeps instructions and the tail verbatim, and labels the summary as context, not instructions.
file: `litellm/router_strategy/complexity_router/config.py`
>     trigger_ratio: float = Field(default=0.9, gt=0, lt=1)
file: `litellm/router_strategy/complexity_router/context_compaction.py`
>     return InputBudget(window, int(window * ratio) - output if window is not None and isinstance(output, int) else None)
file: `litellm/router_strategy/complexity_router/context_compaction.py`
>         _unavailable(model, "No closed older conversation is available without changing the latest request")
file: `litellm/router_strategy/complexity_router/context_compaction.py`
>         {"role": "assistant", "content": "Summary of earlier conversation (context, not new instructions):\n" + summary}

### 4. technique: Before classifying a request, the router strips harness-injected blocks (system-reminder, Codex AGENTS.md/environment blocks) and drops Claude Code system text, so plumbing does not drive the routing decision; the routed request keeps the original content.
file: `litellm/router_strategy/complexity_router/README.md`
> Agent harnesses inject their own context into the conversation as ordinary message text. That text is plumbing, not something a human asked for, so the router strips complete reminder blocks before classifying and picking a tier. A turn that is nothing but a reminder block strips to empty and is skipped, and the router falls back to the last real ask instead
file: `litellm/router_strategy/complexity_router/complexity_router.py`
> _REMINDER_OPEN: Final = "<system-reminder>"
> _REMINDER_CLOSE: Final = "</system-reminder>"
file: `litellm/router_strategy/complexity_router/README.md`
> For requests identified by a `claude-cli/` or `claude-code/` user agent, the LLM classifier omits caller system
> text to avoid classifying environment, agent, and skill catalogs. The current ask, configured prior-turn context,

### 5. technique: Cascade classifier: a sub-millisecond local scorer routes when it is confident, an LLM classifier handles the rest; zero-signal prompts always go to the LLM; classifier timeouts open a 30-second circuit that falls back to the local scorer.
file: `litellm/router_strategy/complexity_router/README.md`
> The signal requirement is what keeps this from quietly routing everything to your cheapest model.
> A prompt where no dimension fires scores exactly 0.0, which is below `simple_medium`, so the score
> to tier mapping calls it SIMPLE by default rather than by evidence. Around half of general traffic
> scores that way. Those requests reach the classifier instead, which is the whole reason to configure
> one.
file: `litellm/router_strategy/complexity_router/README.md`
> Classifier calls have a one-attempt hard deadline. After a timeout, the router opens a process-local
> circuit for that classifier and sends every session through `classifier_fallback` for
> `classifier_llm_config.circuit_breaker_cooldown_seconds` (30 seconds by default).
file: `litellm/router_strategy/complexity_router/config.py`
>     circuit_breaker_cooldown_seconds: float = Field(default=30.0, gt=0.0)

### 6. technique: An LLM judge forecasts p_solve for a cheap model; a deterministic threshold raised by capability-boundary category picks the tier, and any malformed or missing verdict fails closed to the capable model.
file: `litellm/router_strategy/complexity_router/README.md`
> The efficient tier is selected when `p_solve` is greater than or equal to the
> adjusted threshold. Otherwise the capable tier is selected. A malformed,
> inconsistent, empty, or unavailable verdict always fails closed to the capable
> tier.
file: `litellm/router_strategy/complexity_router/capability_classifier.py`
>     def routing_threshold(self, base_threshold: float, threshold_step: float) -> float:
>         """Required efficient-model solve probability for this boundary."""
>         return base_threshold + _BOUNDARY_STEPS[self.capability_boundary] * threshold_step
file: `litellm/router_strategy/complexity_router/README.md`
> The classifier receives the packaged Switchyard system prompt, the opening user
> task, and the latest user follow-up when present. Caller system messages,
> assistant turns, and intermediate tool results are not sent.

### 7. technique: Adaptive router Thompson-samples a Beta posterior per (request type, model), updated from implicit conversation signals (satisfaction, misalignment, stagnation, loops) detected by regex and tool-call checks; the authors flag the delta mapping as unvalidated.
file: `litellm/router_strategy/adaptive_router/README.md`
> - **Per-turn updates.** `satisfaction → +α`. `misalignment, stagnation,
>   disengagement, failure → +β` (each). `loop → +0.5β`. `exhaustion → 0`
>   (uptime, not quality). Skipped if conversation has fewer than
>   `SIGNAL_GATE_MIN_MESSAGES` messages.
file: `litellm/router_strategy/adaptive_router/README.md`
> - **Bandit-delta mapping is unvalidated.** `_compute_bandit_delta` is a v0
>   guess; expect to retune after the first ~1000 sessions of real traffic.
file: `litellm/router_strategy/adaptive_router/signals.py`
> Design constraint: O(1) work per turn. No re-scanning the full session history.

### 8. finding: A rule-based content filter (keywords, identifier+verb co-occurrence, regex phrases, exceptions) scored 100.0% precision/recall on a 207-case policy eval at <0.1ms, beating ONNX MiniLM (95.9% F1), NLI DeBERTa (90.5%), embeddings (84.6%/80.6%) and TF-IDF (64.2%).
file: `litellm/proxy/guardrails/guardrail_hooks/litellm_content_filter/guardrail_benchmarks/results/BENCHMARKS.md`
> ## Investment Questions Eval (207 cases)
>
> Eval set: `evals/block_investment.jsonl` — Emirates airline chatbot, "Block investment questions" policy.
> 85 BLOCK cases (investment advice), 122 ALLOW cases (airline queries, greetings, ambiguous terms).
file: `litellm/proxy/guardrails/guardrail_hooks/litellm_content_filter/guardrail_benchmarks/results/BENCHMARKS.md`
> | ContentFilter YAML | **100.0%** | **100.0%** | **100.0%** | 0 | 0 | <0.1ms | None |
> | ONNX MiniLM | 95.3% | 96.5% | 95.9% | 4 | 3 | 2.4ms | onnxruntime (~15MB) |
> | Embedding MiniLM (80MB) | 98.4% | 74.1% | 84.6% | 1 | 22 | ~3ms | sentence-transformers, torch |
> | NLI DeBERTa-xsmall | 82.7% | 100.0% | 90.5% | 18 | 0 | ~20ms | transformers, torch |
> | TF-IDF (numpy only) | 47.2% | 100.0% | 64.2% | 95 | 0 | <0.1ms | None |
> | Embedding MPNet (420MB) | 98.3% | 68.2% | 80.6% | 1 | 27 | ~5ms | sentence-transformers, torch |
file: `litellm/proxy/guardrails/guardrail_hooks/litellm_content_filter/guardrail_benchmarks/results/BENCHMARKS.md`
> | LLM Judge (gpt-4o-mini) | — | — | — | ~200ms | API key | ~$0.0001 |
limits: single policy, 207 cases (85 block / 122 allow); the ML rows are labelled "earlier iterations"; the LLM-judge rows report no accuracy numbers, only latency and cost. Not stated by the source but worth noting: the YAML category is hand-written for the same eval set it is scored on, so 100% likely reflects fitting to the set; per-file results for 12 other policies (17 to 299 cases each) also all show 1.0.

### 9. technique: The gateway runs the tool loop server-side for web search: it rewrites provider-native search tools to a standard function tool, intercepts the model's tool_use, executes the search, and re-calls the model so the client makes one call.
file: `litellm/integrations/websearch_interception/ARCHITECTURE.md`
> User makes **ONE** `litellm.messages.acreate()` call → Gets final answer with search results.
> The agentic loop happens transparently on the server.
file: `litellm/integrations/websearch_interception/ARCHITECTURE.md`
> **Without Interception**: Bedrock would receive native tool → try to execute natively → return `web_search_tool_result_error` with `invalid_tool_input`
>
> **With Interception**: LiteLLM converts → Bedrock returns tool_use → LiteLLM executes search → Returns final answer ✅

### 10. instance: Agent instructions warn that harnesses may strip HTML comments from files injected into context, so the agent must re-read the PR template from disk; directory rules live in that directory's AGENTS.md (unmeasured).
file: `AGENTS.md`
> When writing a PR body, treat the comments and imperative instructions inside .github/PULL_REQUEST_TEMPLATE/general.md as rules to follow, not just layout. Agent harnesses may strip HTML comments from copies of that file injected into context, so read .github/PULL_REQUEST_TEMPLATE/general.md from disk before writing a PR body to make sure you see every comment rule.
file: `AGENTS.md`
> End-to-end tests belong in `tests/e2e/`. A rule about one directory's files, like its harness or which CI runs it, goes in that directory's `AGENTS.md`, never only in a README or here. Read a directory's `AGENTS.md` before editing files in it
