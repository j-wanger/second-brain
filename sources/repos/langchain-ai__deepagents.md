---
repo: langchain-ai__deepagents
url: https://github.com/langchain-ai/deepagents
commit: 41a282c83d32a66161c8256d8ffc8084f29b65be
studied: 2026-11-16
files_read: [README.md, openwiki/concepts/context-management.md, openwiki/concepts/subagents-skills.md, libs/deepagents/deepagents/middleware/summarization.py, libs/deepagents/deepagents/middleware/filesystem.py, libs/deepagents/deepagents/middleware/rubric.py, libs/deepagents/deepagents/middleware/patch_tool_calls.py, libs/code/deepagents_code/memory_guard.py, libs/code/deepagents_code/output_truncation.py, libs/code/deepagents_code/agent.py, libs/code/deepagents_code/cold_cache.py, libs/code/deepagents_code/goal_rubric.py, libs/evals/UNIFIED_SCORECARD.md, examples/better-harness/README.md, examples/better-harness/better_harness/core.py, examples/rubric_middleware/README.md]
---
LangChain's agent harness SDK (planning, filesystem, sub-agents, summarization and other middleware over LangGraph) plus a coding-agent CLI (dcode), an eval suite and examples.

## Items

### 1. technique: Tool results over 20000 tokens are written to a backend file and replaced by a head/tail preview plus path; ls/glob/grep and read_file are excluded because their oversize output signals a query to narrow.
file: `libs/deepagents/deepagents/middleware/filesystem.py`
>         tool_token_limit_before_evict: int | None = 20000,
file: `libs/deepagents/deepagents/middleware/filesystem.py`
>         tool_token_limit_before_evict: Token limit before evicting a tool result to the
>             filesystem.
>
>             When exceeded, writes the result using the configured backend and replaces it
>             with a truncated preview and file reference.
file: `libs/deepagents/deepagents/middleware/filesystem.py`
> # 1. Tools with built-in truncation (ls, glob, grep):
> #    These tools truncate their own output when it becomes too large. When these tools
> #    produce truncated output due to many matches, it typically indicates the query
> #    needs refinement rather than full result preservation. In such cases, the truncated
> #    matches are potentially more like noise and the LLM should be prompted to narrow
> #    its search criteria instead.

### 2. technique: Auto-compaction triggers at 0.85 of the model's input window and keeps the newest 0.10 (fallback 170000 tokens / 6 messages without a profile); raw messages stay in state and the summary is a view over them, with full history offloaded to a file.
file: `libs/deepagents/deepagents/middleware/summarization.py`
>     if has_profile:
>         return {
>             "trigger": ("fraction", 0.85),
>             "keep": ("fraction", 0.10),
file: `libs/deepagents/deepagents/middleware/summarization.py`
>     return {
>         "trigger": ("tokens", 170000),
>         "keep": ("messages", 6),
file: `openwiki/concepts/context-management.md`
> `SummarizationMiddleware` retains raw `messages` in state. A `SummarizationEvent` records the raw cutoff, generated summary, optional archive path, and creation index; it reconstructs the next model input as the summary followed by the retained raw suffix. Thus an event is an interpretation layer over checkpoint history, rather than replacement of that history.

### 3. technique: A provider context-overflow error triggers summarization plus offloading of large trailing tool results, then at most one smaller retry; irreducible input raises a terminal error instead of looping.
file: `libs/deepagents/deepagents/middleware/summarization.py`
>         - Recognized provider context errors fall back to summarization and
>             offloading large trailing tool results. At most one smaller retry
>             is sent, including when the first request was already summarized.
>         - The complete request is checked against the input budget after
>             summarization. Irreducible input raises `ContextOverflowError`.

### 4. technique: A rubric middleware runs a separate grader sub-agent whenever the agent would finish; needs_revision feedback is injected as a human message and the loop resumes until satisfied, failed or max_iterations.
file: `libs/deepagents/deepagents/middleware/rubric.py`
> `RubricMiddleware` lets a caller declare *what done looks like* via a
> rubric. Each time the agent would otherwise finish — i.e. the model
> returns a response with no further tool calls — the middleware invokes a
> separate grader sub-agent against the transcript. If the grader returns
> `needs_revision`, its feedback is injected as a `HumanMessage` and the
> agent loop resumes. Grading repeats until the grader returns `satisfied`
> or `failed`, or `max_iterations` is reached.

### 5. technique: Machine-managed regions of agent-editable memory files are guarded at the tool layer: edits that touch the block are reverted and an error returned so the model learns the region is off-limits; unreadable files fail closed on delete.
file: `libs/code/deepagents_code/memory_guard.py`
> This middleware intercepts `write_file`/`edit_file` calls targeting the guarded
> file(s), and `delete` calls that would remove them. When a write or edit would
> change or remove the managed block, the model's other edits are kept (though
> surrounding whitespace may be normalized, and a fully removed block is
> re-appended rather than restored in place) while the managed block is restored,
> and an error is returned so the model learns the region is machine-managed.

### 6. technique: Tool restrictions are re-applied to every sub-agent, and assembly refuses a precompiled sub-agent whose middleware cannot be injected, so delegation via task cannot escape a filesystem allowlist.
file: `libs/code/deepagents_code/agent.py`
>             compiled specs: fail loud rather than silently exposing an
>             unrestricted filesystem via `task` delegation.
file: `openwiki/concepts/subagents-skills.md`
> An explicit `--allow-fs-tools` list replaces the main graph's default `FilesystemMiddleware` and supplies matching restricted filesystem middleware to every synchronous declarative child, including dcode's fallback worker.

### 7. technique: An empty reply the provider truncated (max tokens, content filter, context window) becomes a typed error instead of a silent successful finish; sub-agent truncations become task-tool errors or warnings to the parent.
file: `libs/code/deepagents_code/output_truncation.py`
> LangChain has no normalized stop reason, so each provider's raw metadata is
> read here. `output_truncation` classifies one message. `EmptyTruncatedReplyMiddleware`
> turns an empty, truncated reply into a typed error, so the run fails visibly
> instead of ending as a silent success with nothing to show. Subagent failures
> become task-tool errors, while partial answers carry a warning to the parent.

### 8. technique: Before each run, tool calls in history with no matching tool result (dangling after an interrupt) are patched so the message sequence stays valid for the provider.
file: `libs/deepagents/deepagents/middleware/patch_tool_calls.py`
>     def before_agent(self, state: AgentState, runtime: Runtime[Any]) -> dict[str, Any] | None:  # noqa: ARG002
>         """Before the agent runs, handle dangling tool calls from any AIMessage."""

### 9. instance: Optional idle compaction is timed to prompt-cache expiry (final 20% of the window, no more than 120 seconds before), treating cache warmth as a cost trade-off separate from context-limit safety (unmeasured).
file: `openwiki/concepts/context-management.md`
> `history.idle_compaction_tokens` defaults to `0` (disabled). A positive setting enables a dcode UI optimization, not SDK automatic compaction. The UI schedules at most one server offload per thread and prompt-cache expiry window, only in the final 20% of a known cache window and no more than 120 seconds before expiry.

### 10. technique: Harness optimization loop: an outer agent edits allowed harness surfaces (prompt, tools, skills, middleware) and a change is kept only if combined train+holdout pass count rises; the holdout thus also drives selection, so it is not a clean held-out set.
file: `examples/better-harness/better_harness/core.py`
>         current_combined = current_train.passed + current_holdout.passed
>         candidate_combined = train.passed + holdout.passed
>         accepted = candidate_combined > current_combined
file: `examples/better-harness/README.md`
> 5. keeps the change only if the combined pass count improves

### 11. finding: On the bare Deep Agents harness lite eval profile (15+11+10 tasks, three rollouts), micro avg@k ranks sol 0.528, Opus 0.407, terra 0.398, luna 0.370, Sonnet 5 0.278, GLM-5.2 0.241; context-retrieval is near-saturated while autonomous tasks stay low.
file: `libs/evals/UNIFIED_SCORECARD.md`
> Lite, by **micro avg@k**: **sol 0.528 > opus 0.407 > terra 0.398 > luna 0.370 > Sonnet 5 0.278 > GLM-5.2 0.241**.
>
> The frozen lite profile uses 15 autonomous, 11 conversation, and 10 context tasks, with three rollouts per task.
file: `libs/evals/UNIFIED_SCORECARD.md`
> | autonomous (harbor-index) | 0.400 | 0.311 | 15 |
> | conversation (tau3-subset) | 0.545 | 0.394 | 11 |
> | context (context-retrieval) | 1.000 | 1.000 | 10 |
limits: lite is a frozen difficulty-frontier subset, 3 rollouts per task, binary rewards, `agent_impl=bare`, docker sandbox; context category graded by a model judge (gpt-5.6-luna or terra); full-profile autonomous runs scored 14 of 246 errored trials as failures.
