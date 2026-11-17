---
repo: openai__openai-agents-python
url: https://github.com/openai/openai-agents-python
commit: e355d69152d4f4730dfb03b63dbce53e8d9f5d8c
studied: 2026-11-16
files_read: [README.md, AGENTS.md, PLANS.md, docs/agents.md, docs/guardrails.md, docs/handoffs.md, docs/sandbox/memory.md, src/agents/agent.py, src/agents/extensions/tool_output_trimmer.py, src/agents/handoffs/history.py, src/agents/memory/openai_responses_compaction_session.py, src/agents/sandbox/config.py, src/agents/sandbox/memory/phase_one.py, src/agents/sandbox/memory/storage.py, src/agents/sandbox/memory/prompts/memory_read_prompt.md, src/agents/sandbox/memory/prompts/rollout_extraction_prompt.md, src/agents/sandbox/util/token_truncation.py]
---
OpenAI's Python Agents SDK: agent loop, tools, handoffs, guardrails, sessions, tracing, and sandboxed agents with file-based cross-run memory.

## Items

### 1. technique: Before each model call, tool outputs older than the last 2 user turns and over 500 chars are replaced by a labeled 200-char preview; recent turns stay at full fidelity.
file: `src/agents/extensions/tool_output_trimmer.py`
> The trimmer operates as a sliding window: the last ``recent_turns`` user messages (and
> all items after them) are never modified. Older tool outputs that exceed
> ``max_output_chars`` — and optionally belong to ``trimmable_tools`` — are replaced with a
> compact preview.
file: `src/agents/extensions/tool_output_trimmer.py`
>     recent_turns: int = 2
>     max_output_chars: int = 500
>     preview_chars: int = 200
file: `src/agents/extensions/tool_output_trimmer.py`
>         summary = (
>             f"[Trimmed: {display_name} output — {output_len} chars → "
>             f"{self.preview_chars} char preview]\n{preview}..."
>         )

### 2. technique: Cross-run memory with progressive disclosure: a small summary is injected into the developer prompt; the agent searches an index file and opens per-run summaries only when needed, with a budget of about 4-6 search steps.
file: `docs/sandbox/memory.md`
> Memory reads use progressive disclosure. At the start of a run, the SDK injects a small summary (`memory_summary.md`) of generally useful tips, user preferences, and available memories into the agent's developer prompt. This gives the agent enough context to decide whether prior work may be relevant.
file: `src/agents/sandbox/memory/prompts/memory_read_prompt.md`
> - Keep memory lookup lightweight: ideally <= 4-6 search steps before main work.
> - Avoid broad scans of all rollout summaries.

### 3. technique: Memory is written in two phases after the session closes: per-conversation extraction (rollout truncated to 150_000 tokens with an explicit omission marker) then consolidation that keeps only the newest 256 raw memories by default.
file: `docs/sandbox/memory.md`
> 1. Phase 1: conversation extraction. A memory-generating model processes one accumulated conversation file and generates a conversation summary. System, developer, and reasoning content are omitted. If the conversation is too long, it is truncated to fit within the context window, with the beginning and end preserved. It also generates a raw memory extract: compact notes from the conversation that Phase 2 can consolidate.
> 2. Phase 2: layout consolidation. A consolidation agent reads raw memories for one memory layout, opens conversation summaries when more evidence is needed, and extracts patterns into `MEMORY.md` and `memory_summary.md`.
file: `src/agents/sandbox/memory/phase_one.py`
> _PHASE_ONE_ROLLOUT_TOKEN_LIMIT = 150_000
file: `src/agents/sandbox/memory/phase_one.py`
>     "Do not assume the rendered rollout below is complete.]"
file: `src/agents/sandbox/config.py`
>     max_raw_memories_for_consolidation: int = 256
file: `docs/sandbox/memory.md`
> If recent raw memories exceed `max_raw_memories_for_consolidation` (defaults to 256), Phase 2 keeps only memories from the newest conversations and removes older ones. Recency is based on the last time the conversation is updated. This forgetting mechanism helps memories reflect the newest environment.

### 4. idea: A memory writer should apply a minimum-signal gate and write nothing when a future agent would not act better; outcomes where only the assistant claims success count as uncertain.
file: `src/agents/sandbox/memory/prompts/rollout_extraction_prompt.md`
> Before returning output, ask:
> "Will a future agent plausibly act better because of what I write here?"
file: `src/agents/sandbox/memory/prompts/rollout_extraction_prompt.md`
> - Uncertain: no clear signal, or only the assistant claims success without validation.

### 5. idea: Decide whether to re-verify a remembered fact by weighing drift risk against verification cost; when answering from unverified memory, say so.
file: `src/agents/sandbox/memory/prompts/memory_read_prompt.md`
> - If a fact is likely to drift and is cheap to verify, verify it before answering.
> - If a fact is likely to drift but verification is expensive, slow, or disruptive,
>   it is acceptable to answer from memory in an interactive turn, but you should say
>   that it is memory-derived, note that it may be stale, and consider offering to
>   refresh it live.

### 6. technique: Middle truncation by approximate token budget (4 bytes per token) keeps prefix and suffix, inserts a count of removed tokens, and prepends total line count.
file: `src/agents/sandbox/util/token_truncation.py`
> APPROX_BYTES_PER_TOKEN = 4
file: `src/agents/sandbox/util/token_truncation.py`
>         return f"…{removed_count} tokens truncated…"
file: `src/agents/sandbox/util/token_truncation.py`
>     prefix = f"Total output lines: {total_lines}\n\n"

### 7. technique: On handoff, tool calls, tool outputs and reasoning from the prior agent are collapsed into a wrapped conversation-history summary instead of forwarded verbatim (opt-in beta).
file: `src/agents/handoffs/history.py`
> # Item types that are summarized in the conversation history.
> # They should not be forwarded verbatim to the next agent to avoid duplication.
> _SUMMARY_ONLY_INPUT_TYPES = {
>     "function_call",
>     "function_call_output",
>     # Reasoning items can become orphaned after other summarized items are filtered.
>     "reasoning",
> }
file: `docs/handoffs.md`
> Nested handoff history is available as an opt-in beta and is disabled by default while we stabilize it.

### 8. technique: Session history compaction triggers by default once 10 or more candidate items (excluding user messages) accumulate.
file: `src/agents/memory/openai_responses_compaction_session.py`
> def default_should_trigger_compaction(context: dict[str, Any]) -> bool:
>     """Default decision: compact when >= 10 candidate items exist."""
>     return len(context["compaction_candidate_items"]) >= DEFAULT_COMPACTION_THRESHOLD

### 9. technique: Forced tool_choice is reset to auto after a tool call, so a forced tool cannot loop forever.
file: `src/agents/agent.py`
>     reset_tool_choice: bool = True
>     """Whether to reset the tool choice to the default value after a tool has been called. Defaults
>     to True. This ensures that the agent doesn't enter an infinite loop of tool usage."""
file: `docs/agents.md`
> The infinite loop is because tool results are sent to the LLM, which then generates another tool call because of `tool_choice`, ad infinitum.

### 10. idea: Run a cheap guardrail model before an expensive agent; blocking mode guarantees no tokens or tool calls are spent on rejected input, parallel mode trades that for latency.
file: `docs/guardrails.md`
> - **Parallel execution** (default, `run_in_parallel=True`): The guardrail runs concurrently with the agent's execution. This provides the best latency since both start at the same time. However, if the guardrail's tripwire is triggered, the agent may have already consumed tokens and executed tools before being cancelled.
file: `docs/guardrails.md`
> - **Blocking execution** (`run_in_parallel=False`): The guardrail runs and completes *before* the agent starts. If the guardrail tripwire is triggered, the agent never executes, preventing token consumption and tool execution. This is ideal for cost optimization and when you want to avoid potential side effects from tool calls.

### 11. instance: Coding agents working on the repo must keep a self-contained living ExecPlan with progress, surprises, decision log and retrospective so work can resume from the plan alone. (unmeasured)
file: `PLANS.md`
> - Discussing: record decisions and rationale inside the plan so work can be resumed later using only the ExecPlan.
file: `PLANS.md`
> - Living document: revise Progress, Surprises & Discoveries, Decision Log, and Outcomes & Retrospective as work proceeds while keeping the plan self-contained.
