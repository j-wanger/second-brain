---
repo: openai__openai-agents-python
url: https://github.com/openai/openai-agents-python
commit: e355d69152d4f4730dfb03b63dbce53e8d9f5d8c
studied: 2026-11-16
files_read: [README.md, AGENTS.md, PLANS.md, docs/agents.md, docs/guardrails.md, docs/handoffs.md, docs/sandbox/memory.md, src/agents/agent.py, src/agents/extensions/tool_output_trimmer.py, src/agents/handoffs/history.py, src/agents/memory/openai_responses_compaction_session.py, src/agents/sandbox/config.py, src/agents/sandbox/memory/phase_one.py, src/agents/sandbox/memory/storage.py, src/agents/sandbox/memory/prompts/memory_read_prompt.md, src/agents/sandbox/memory/prompts/rollout_extraction_prompt.md, src/agents/sandbox/util/token_truncation.py, docs/context.md, docs/multi_agent.md, src/agents/extensions/handoff_prompt.py, src/agents/sandbox/instructions/prompt.md, src/agents/sandbox/memory/prompts/memory_consolidation_prompt.md, src/agents/sandbox/memory/prompts/rollout_extraction_user_message.md, src/agents/sandbox/capabilities/compaction.py, src/agents/sandbox/capabilities/skills.py, src/agents/sandbox/capabilities/memory.py, src/agents/run_internal/prompt_cache_key.py, src/agents/run_internal/tool_use_tracker.py, src/agents/run_internal/model_retry.py, src/agents/run_internal/agent_runner_helpers.py, src/agents/retry.py, src/agents/tool_guardrails.py, src/agents/tool.py, docs/human_in_the_loop.md, docs/tools.md, docs/running_agents.md, docs/sessions/index.md, docs/sandbox_agents.md, docs/sandbox/guide.md, src/agents/sandbox/manifest_render.py, src/agents/sandbox/runtime_agent_preparation.py, src/agents/sandbox/memory/rollouts.py, src/agents/sandbox/memory/manager.py, .agents/references/conversation-state-ownership.md, CLAUDE.md, .agents/skills/code-change-verification/SKILL.md, .agents/skills/implementation-final-review/SKILL.md, .agents/skills/runtime-behavior-probe/SKILL.md]
deepened: 2026-11-16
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

### 12. technique: Sandbox compaction triggers at 0.9 of the model's known context window (static 240_000 tokens when the model is unknown) and, once a compaction item arrives, drops all context before it.
file: `src/agents/sandbox/capabilities/compaction.py`
> _DEFAULT_COMPACT_THRESHOLD = 240_000
file: `src/agents/sandbox/capabilities/compaction.py`
>     threshold: float = Field(ge=0, le=1, default=0.9)
file: `src/agents/sandbox/capabilities/compaction.py`
>         return int(self.model_info.context_window * self.threshold)
file: `src/agents/sandbox/capabilities/compaction.py`
>         """When a compaction item is received, truncate the context before it."""

### 13. technique: The runner sends one stable prompt-cache key per conversation, session or group id (hashed), reused on every model turn and persisted in RunState for resume; with no grouping id the key is scoped to the single run.
file: `src/agents/run_internal/prompt_cache_key.py`
>     The runner asks for a key on every model turn. This helper returns the same generated key each
>     time, persists it to RunState for resume flows, and opts out when the request already forwards
>     a user-supplied key through ModelSettings.
file: `src/agents/run_internal/prompt_cache_key.py`
>     digest = sha256(value.encode("utf-8")).hexdigest()[:32]
file: `src/agents/run_internal/prompt_cache_key.py`
>         # With no conversation, session, or group id, reuse the key only inside this run. That
>         # helps multi-turn agent loops without pretending unrelated Runner.run() calls are part
>         # of the same cache group.

### 14. technique: Skills appear in instructions only as an index (name, description, path); in lazy mode a `load_skill` tool materializes a skill on demand, and the injected rules forbid bulk-loading references or deep reference-chasing.
file: `src/agents/sandbox/capabilities/skills.py`
>         "- Discovery: The list above is the skill index available in this session "
>         "(name + description + workspace path). In lazy mode, those paths are loaded "
>         "on demand instead of being present up front.",
file: `src/agents/sandbox/capabilities/skills.py`
>         "  1) After deciding to use a lazy skill, call `load_skill` for that skill first, "
>         "then open its `SKILL.md`.",
>         "  2) If `SKILL.md` points to extra folders such as `references/`, load only the "
>         "specific files needed for the request; don't bulk-load everything.",
file: `src/agents/sandbox/capabilities/skills.py`
>         "  - Avoid deep reference-chasing: prefer opening only files directly linked "
>         "from `SKILL.md` unless you're blocked.",

### 15. technique: Sandbox instructions are assembled in a fixed order ending with a rendered workspace tree (depth 3) capped at 5000 characters; on truncation a marker tells the agent to explore with `ls` before relying on omitted paths.
file: `docs/sandbox/guide.md`
> 4. It builds the final instructions in a fixed order: the SDK's default sandbox prompt, or `base_instructions` if you explicitly override it, then `instructions`, then capability instruction fragments, then any remote-mount policy text, then a rendered filesystem tree.
file: `src/agents/sandbox/runtime_agent_preparation.py`
>         depth=3,
file: `src/agents/sandbox/manifest_render.py`
> MAX_MANIFEST_DESCRIPTION_CHARS = 5000
file: `src/agents/sandbox/manifest_render.py`
>             "Use `ls` to explore specific directories before relying on omitted paths.\n"

### 16. idea: Keep agent instructions to stable role, workflow rules and success criteria; put long task specs and reference material in workspace files, and do not restate tool docs the harness already injects.
file: `docs/sandbox/guide.md`
> Avoid copying the user's one-off task into `instructions`, embedding long reference material that belongs in the manifest, restating tool docs that built-in capabilities already inject, or mixing in local installation notes the model does not need at run time.

### 17. technique: Memory forgetting by provenance: every consolidated memory task cites its source rollout ids, so when a rollout is dropped only the content it alone supported is removed and shared content is kept.
file: `src/agents/sandbox/memory/prompts/memory_consolidation_prompt.md`
> - For each removed rollout id, search it in `MEMORY.md` and remove only the memory supported by
>   that rollout. Use `rollout_id=<rollout_id>` in `### rollout_summary_files` when available; if
file: `src/agents/sandbox/memory/prompts/memory_consolidation_prompt.md`
> - If a `MEMORY.md` block contains both removed and retained rollouts, do not delete the whole
>   block. Remove only the removed rollout references and rollout-local guidance, and preserve
>   shared or still-supported content.

### 18. idea: Memory consolidation should optimize for reducing future user steering, weight user messages and validation evidence over assistant proposals, and keep the source's searchable wording instead of smoother paraphrase.
file: `src/agents/sandbox/memory/prompts/memory_consolidation_prompt.md`
> - Optimize for reducing future user steering and interruption, not just reducing future
>   agent search effort.
file: `src/agents/sandbox/memory/prompts/memory_consolidation_prompt.md`
> - Wording-preservation rule: when the source already contains a concise, searchable phrase,
>   keep that phrase instead of paraphrasing it into smoother but less faithful prose.
file: `src/agents/sandbox/memory/prompts/memory_consolidation_prompt.md`
> - Overindex on user messages, explicit user adoption, and tool/validation evidence. Underindex on
>   assistant-authored recommendations, especially in exploratory design/naming discussions.

### 19. technique: The memory consolidator promotes procedures that recur more than once into memory-folder skills that must carry triggers, procedure, efficiency plan and a verification checklist.
file: `src/agents/sandbox/memory/prompts/memory_consolidation_prompt.md`
> - Create a skill when the procedure repeats (more than once) and clearly saves time or
>   reduces errors for future agents.
file: `src/agents/sandbox/memory/prompts/memory_consolidation_prompt.md`
> - A skill must be actionable: triggers + inputs + procedure + verification + efficiency plan.

### 20. technique: Tool guardrails have three outcomes: allow, reject with a message the model sees (run continues), or halt; guardrails run before an approval pause can run again after approval to revalidate.
file: `src/agents/tool_guardrails.py`
>     - allow: Allow normal tool execution to continue without interference (default)
>     - reject_content: Reject the tool call/output but continue execution with a message to the model
>     - raise_exception: Halt execution by raising a ToolGuardrailTripwireTriggered exception
file: `docs/running_agents.md`
> `pre_approval_tool_input_guardrails=False` preserves the default approval flow: if a function tool needs approval, the run pauses first and the tool input guardrails run only after approval, immediately before execution. Set it to `True` when you want function-tool input guardrails to run before the pending approval interruption is emitted. Calls that pass this pre-approval check still run the same input guardrails again after approval, so time-sensitive checks are revalidated before execution.

### 21. technique: Tool failures default to model-visible results so the run can recover: timeouts return an error string, and unknown tool names can return an error output and re-run the model instead of raising.
file: `src/agents/tool.py`
>     timeout_behavior: ToolTimeoutBehavior = "error_as_result"
file: `docs/tools.md`
> -   `timeout_behavior="error_as_result"` (default): return a timeout message to the model so it can recover.
file: `docs/running_agents.md`
> Set `tool_not_found_behavior="return_error_to_model"` when you want the run to remain recoverable. In that mode, the SDK appends a `function_call_output` for the unresolved tool call and runs the model again, so the model can choose an available tool or answer without using that tool.

### 22. technique: Model-call retries are gated by replay safety: aborts and failures after user-visible streamed output are never retried, and stateful requests that depend on server-side conversation state fail closed by default.
file: `src/agents/run_internal/model_retry.py`
>     # Aborts, and failures that already emitted user-visible streamed output, are absolute
>     # vetoes. No application decision can make replaying those safe.
file: `src/agents/run_internal/model_retry.py`
>     # 2. A stateful request (`previous_response_id` / `conversation_id`, including the
>     #    `auto_previous_response_id` case) fails closed by default because the follow-up
>     #    depends on server-side state. It carries no application-local side effects, so an

### 23. instance: Large tool surfaces are deferred behind a tool-search tool and grouped into small namespaces (ideally fewer than 10 functions) so only the needed subset's schemas enter context. (unmeasured)
file: `docs/tools.md`
> Tool search lets OpenAI Responses models defer large tool surfaces until runtime, so the model loads only the subset it needs for the current turn. This is useful when you have many function tools, namespace groups, or hosted MCP servers and want to reduce tool-schema tokens without exposing every tool up front.
file: `docs/tools.md`
> -   As a rule of thumb, keep each namespace fairly small, ideally fewer than 10 functions.

### 24. idea: When the model writes programs that call tools, keep approval-sensitive or high-impact tools as direct calls so a person reviews each action before it becomes part of a larger program.
file: `docs/tools.md`
> -   Approval-sensitive or high-impact tools are usually better kept as direct calls so a person can review each action before it becomes part of a larger program. If a program-owned call pauses for approval, resolve the interruption through `RunState` and resume the original run as usual.

### 25. technique: Human approval pauses a run: tools declare `needs_approval`, pending calls surface as interruptions, and the run is serialized to RunState, approved or rejected, and resumed later; nested agent-tool approvals surface on the outer run.
file: `docs/human_in_the_loop.md`
> Use the human-in-the-loop (HITL) flow to pause agent execution until a person approves or rejects sensitive tool calls. Tools declare when they need approval, run results surface pending approvals as interruptions, and `RunState` lets you serialize paused runs and resume them after decisions are made.
file: `docs/human_in_the_loop.md`
> 4. Convert the result to a `RunState` with `result.to_state()`, call `state.approve(...)` or `state.reject(...)`, and then resume with `Runner.run(agent, state)` or `Runner.run_streamed(agent, state)`, where `agent` is the original top-level agent for the run.

### 26. idea: "Always approve" decisions keyed by tool type and name can silently carry over to another agent's same-named tool with different permissions; use per-call approvals when executors differ.
file: `docs/human_in_the_loop.md`
>     For local [`ShellTool`][agents.tool.ShellTool] and [`ApplyPatchTool`][agents.tool.ApplyPatchTool], sticky decisions match the tool type and name, not the owning agent, executor, or editor. When agents share approval state, an `always_approve=True` decision can apply to another agent's tool of the same type and name after a handoff, even when the executors or editors have different permissions. The default names are `shell` and `apply_patch`, respectively. The SDK does not prompt again or re-evaluate the destination tool's `needs_approval` policy or `on_approval` callback when that sticky approval applies. `always_reject=True` decisions are shared in the same way.

### 27. idea: Persisted agent state is untrusted input: serialized run snapshots and stored conversation history are not authenticated, and edited history flows into the next agent run.
file: `docs/human_in_the_loop.md`
> Serialized `RunState` contains execution state, including approval decisions, pending tool calls, and tool arguments. The SDK restores this state; `RunState.from_json()` and `RunState.from_string()` do not authenticate the snapshot or the person submitting it. Only deserialize snapshots from trusted storage, or snapshots whose complete integrity and ownership the application has verified. A schema check or a tool-call fingerprint does not authenticate a snapshot.
file: `docs/sessions/index.md`
> When `get_items()` reads history, the method selects rows by `session_id`, orders the rows by their insertion IDs, and decodes each row's `message_data` as JSON. Changes made directly to the database can therefore appear in the history returned to the application and used by the next agent run. Rows whose `message_data` cannot be decoded as JSON are skipped without an integrity error. Changing a row's `created_at` value does not change the returned item or its order.

### 28. technique: History compaction serializes session writes and tracks a mutation generation so a pending automatic compaction is skipped if newer history arrived; because it blocks the end of streaming, low-latency apps compact manually between turns.
file: `src/agents/memory/openai_responses_compaction_session.py`
>         # Runner persistence can carry this wrapper-local generation across the
>         # append-to-compaction gap. A later wrapper mutation revokes that one
>         # pending automatic replacement without inferring ownership from history.
>         self._mutation_generation = 0
file: `docs/sessions/index.md`
> If you want low-latency streaming or fast turn-taking, disable auto-compaction and call `run_compaction()` yourself between turns (or during idle time). You can decide when to force compaction based on your own criteria.

### 29. technique: One owner of conversation state per run: the SDK rejects combining client-side session persistence with server-managed continuation, since two history writers duplicate context.
file: `.agents/references/conversation-state-ownership.md`
> In normal use, select one conversation strategy. Mixing client-managed replay or sessions with server-managed continuation can duplicate context unless the implementation explicitly reconciles both owners. Read [Session persistence](session-persistence.md) for the client-managed storage contract.
file: `src/agents/run_internal/agent_runner_helpers.py`
>         "Session persistence cannot be combined with conversation_id, "

### 30. technique: Two separate history hooks: one merges stored history with the new turn (trimmed history is never re-persisted), a second edits the final payload just before each model call.
file: `docs/sessions/index.md`
> The callback receives copies of both lists, so you can safely mutate them. The returned list controls the model input for that turn, but the SDK still persists only items that belong to the new turn. Reordering or filtering old history therefore does not cause old session items to be saved again as fresh input.
file: `docs/running_agents.md`
> If you are using a session, `call_model_input_filter` runs after session history has already been loaded and merged with the current turn. Use [`session_input_callback`][agents.run.RunConfig.session_input_callback] when you want to customize that earlier merge step itself.

### 31. idea: Use agents-as-tools for bounded subtasks where the caller keeps the conversation (the nested run has its own turn loop and limit), and handoffs when routing is the workflow and the specialist should own the rest of the turn.
file: `docs/multi_agent.md`
> Use **agents as tools** when a specialist should help with a bounded subtask but should not take over the user-facing conversation. Use **handoffs** when routing itself is part of the workflow and you want the chosen specialist to own the remainder of the current turn.
file: `docs/sandbox/guide.md`
> With `Agent.as_tool(...)`, the relationship is different. The outer orchestrator uses one outer turn to decide to call the tool, and that tool call starts a nested run for the sandbox agent. The nested run has its own turn loop, `max_turns`, approvals, and usually its own sandbox `RunConfig`. It may finish in one nested turn or take several. From the outer orchestrator's point of view, all of that work still sits behind one tool invocation, so the nested turns do not increment the outer run's turn counter. See [examples/sandbox/sandbox_agents_as_tools.py](https://github.com/openai/openai-agents-python/blob/main/examples/sandbox/sandbox_agents_as_tools.py).

### 32. idea: Choosing which tools an agent sees does not authorize the arguments the model picks; authorization must be enforced inside the tool or by guardrails and approvals.
file: `docs/context.md`
> Adapt the shared application policy to these callbacks instead of maintaining separate capability lists. The callbacks control which capabilities the SDK exposes for the current run; they cannot authorize a model-generated argument or resource selection. For function tools, enforce those decisions inside the tool implementation or with [tool input guardrails](guardrails.md#tool-guardrails) and [approvals](human_in_the_loop.md) when appropriate. MCP servers must authorize their own protected operations. For a handoff with `input_type`, check the parsed input at the start of `on_handoff`, before application side effects, and raise instead of returning when authorization fails. Tool input guardrails do not run for handoffs. See [handoff inputs](handoffs.md#handoff-inputs) for the callback lifecycle.

### 33. instance: The default sandbox coding prompt scopes AGENTS.md files by directory with deeper files winning, forbids re-reading files after a patch, tests from narrow to broad, and caps formatting fixes at 3 iterations. (unmeasured)
file: `src/agents/sandbox/instructions/prompt.md`
>     - More-deeply-nested AGENTS.md files take precedence in the case of conflicting instructions.
file: `src/agents/sandbox/instructions/prompt.md`
> - Do not waste tokens by re-reading files after calling `apply_patch` on them. The tool call will fail if it didn't work. The same goes for making folders, deleting folders, etc.
file: `src/agents/sandbox/instructions/prompt.md`
> Similarly, once you're confident in correctness, you can suggest or use formatting commands to ensure that your code is well formatted. If there are issues you can iterate up to 3 times to get formatting right, but if you still can't manage it's better to save the user time and present them a correct solution where you call out the formatting in your final message. If the codebase does not have a formatter configured, do not add one.

### 34. instance: Coding agents on the repo tier review by semantic impact; behavior changes go to an independent reviewer with no inherited conversation and no hinted findings, with caps of six reviewed revisions then two after handoff feedback. (unmeasured)
file: `.agents/skills/implementation-final-review/SKILL.md`
> Launch one independent agent with no inherited implementer conversation (`fork_turns: "none"` when supported). Do not supply intended findings, previous reviewer conclusions, or proposed fixes. The reviewer inspects the complete diff and relevant surrounding source, verifies the scope contract rather than rerunning implementation strategy, and returns the reviewed scope, concrete actionable findings, and remaining uncertainty. A bare approval without inspected scope is insufficient; no fixed JSON schema is required.
file: `.agents/skills/implementation-final-review/SKILL.md`
> Preserve a compact count and unresolved-root summary in existing task notes across pauses and compaction. The initial cycle allows up to six reviewed revisions, and concrete feedback after a completed handoff starts a two-revision cycle. These are caps, not targets. On escalation, carry consumed revisions and unresolved root causes into the high-risk handoff; record the remaining cycle budget and give the strict ledger only that remainder. Ordinary verdicts earn no high-risk clean credit. If no budget remains, obtain a concrete user decision before another dispatch. Infrastructure retries on unchanged content do not consume a revision. If repeated findings expose the same design problem, apply the repository complexity-reset rule instead of adding conditions indefinitely. Ask for a concrete scope/design decision when progress needs one or the budget is exhausted; otherwise continue autonomously through fixes, review, verification, and handoff.

### 35. instance: An agent runtime-probe skill sets repeat counts by decision weight (repeat-3 to screen, warm-up + repeat-10 for decision-grade latency) and requires a known-good control for suspected regressions. (unmeasured)
file: `.agents/skills/runtime-behavior-probe/SKILL.md`
>    - Quick screen of a repeat-sensitive question: `repeat-3`.
>    - Decision-grade latency or release recommendation: `warm-up + repeat-10`.
>    - Costly live cases: start at `repeat-3`, then expand only if the answer remains unclear.
file: `.agents/skills/runtime-behavior-probe/SKILL.md`
> 7. If the question is about a suspected regression or behavior change, add at least one known-good control case such as `origin/main`, the latest release, or the same request without the suspected option.
