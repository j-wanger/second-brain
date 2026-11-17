---
repo: OpenHands__software-agent-sdk
url: https://github.com/OpenHands/software-agent-sdk
commit: c76d30534b549616266ea737fdbffb2803561dc9
studied: 2026-11-16
files_read: [README.md, AGENTS.md, openhands-sdk/openhands/sdk/context/README.md, openhands-sdk/openhands/sdk/context/condenser/README.md, openhands-sdk/openhands/sdk/context/condenser/llm_summarizing_condenser.py, openhands-sdk/openhands/sdk/context/condenser/prompts/summarizing_system.j2, openhands-sdk/openhands/sdk/utils/truncate.py, openhands-sdk/openhands/sdk/security/ensemble.py, openhands-sdk/openhands/sdk/security/defense_in_depth/policy_rails.py, openhands-sdk/openhands/sdk/security/llm_analyzer.py, openhands-sdk/openhands/sdk/security/risk.py, openhands-sdk/openhands/sdk/conversation/stuck_detector.py, openhands-sdk/openhands/sdk/conversation/types.py, openhands-sdk/openhands/sdk/critic/impl/empty_patch.py, openhands-sdk/openhands/sdk/subagent/AGENTS.md, openhands-tools/openhands/tools/preset/subagents/code_explorer.md, scripts/event_sourcing_benchmarks/README.md, .agents/skills/write-behavior-test.md, .agents/skills/run-eval.md, .pr/deepseek-live-validation.md]
---
The OpenHands Python agent SDK, tools and agent server: an event-sourced agent loop with condensers, security analyzers and confirmation policies, stuck detection, critics, sub-agents and skills. Most of its context and safety mechanisms are in code, not only docs.

## Items

### 1. technique: Condensation replaces the older half of the event view with one LLM summary, kept out of the first keep_first events, and recorded as a tombstone event in an append-only log
file: `openhands-sdk/openhands/sdk/context/condenser/README.md`
> At regular intervals, or when requested by the agent or a user, the context window is condensed by replacing the first half of all events with a single summary event.
file: `openhands-sdk/openhands/sdk/context/condenser/README.md`
> Since we can only add data to an append-only structure, we mark condensations with a special [`Condensation`](../../event/condenser.py) event. These are similar to _tombstones_ in Apache systems like Cassandra and Kafka, and contain information about how to apply a condensation.
file: `openhands-sdk/openhands/sdk/context/condenser/llm_summarizing_condenser.py`
> _DEFAULT_MAX_SIZE: Final[int] = 80
> _DEFAULT_KEEP_FIRST: Final[int] = 4

### 2. idea: Condense regularly rather than only at the limit: it bounds per-call cost and keeps each prompt-cache rebuild cheap, while recursive summaries keep early context and the recent half stays verbatim
file: `openhands-sdk/openhands/sdk/context/condenser/README.md`
> 1. **Per-completion cost**: by regularly condensing, the context window stays bounded and completions use less tokens.
> 2. **Cache optimization**: condensation destroys the prompt cache, but doing so regularly keeps the cost of rebuilding the prompt cache low.
> 3. **Early context**: events are summarized, and summaries are also summarized in future condensations, so important information stays in the context.
> 4. **Recent context**: the back half of the context is untouched, so the agent has an easy time continuing the current task.

### 3. technique: Soft vs hard condensation triggers: size limits skip condensation when it would break message structure; an explicit request forces a hard reset that summarizes everything after the system prompt, retrying 5 times with event strings shrunk by 0.8
file: `openhands-sdk/openhands/sdk/context/condenser/README.md`
> When that happens, the condenser has to determine if condensation is _needed_ right now or if we're just trying to maintain our upper bound on the size of the context. In the latter situation the condenser just returns the view uncondensed.
file: `openhands-sdk/openhands/sdk/context/condenser/llm_summarizing_condenser.py`
> hard_context_reset_max_retries: int = Field(default=5, gt=0)
file: `openhands-sdk/openhands/sdk/context/condenser/llm_summarizing_condenser.py`
> hard_context_reset_context_scaling: float = Field(default=0.8, gt=0.0, lt=1.0)
file: `openhands-sdk/openhands/sdk/context/condenser/llm_summarizing_condenser.py`
> if len(forgotten_events) < len(view) * self.minimum_progress:

### 4. technique: The summarizer prompt asks for a fixed state schema (user context, task IDs and statuses, completed, pending, code state, tests, VCS status) so task tracking survives condensation
file: `openhands-sdk/openhands/sdk/context/condenser/prompts/summarizing_system.j2`
> If the events being summarized contain ANY task-tracking, you MUST include a TASK_TRACKING section to maintain continuity.
> When referencing tasks make sure to preserve exact task IDs and statuses.
file: `openhands-sdk/openhands/sdk/context/condenser/prompts/summarizing_system.j2`
> VERSION_CONTROL_STATUS: {Repository state, current branch, PR status, commit history}

### 5. technique: Oversized tool output keeps head and tail around a notice; the full output is saved to a hash-named file and the notice gives its path and the line where the cut starts
file: `openhands-sdk/openhands/sdk/utils/truncate.py`
> DEFAULT_TRUNCATE_NOTICE_WITH_PERSIST = (
>     "<response clipped><NOTE>Due to the max output limit, only part of the full "
>     "response has been shown to you. The complete output has been saved to "
>     "{file_path} - you can use other tools to view the full content (truncated "
>     "part starts around line {line_num}).</NOTE>"
> )
file: `openhands-sdk/openhands/sdk/utils/truncate.py`
> content_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()[:8]

### 6. technique: Security analyzers are fused by worst-case risk, a crashing analyzer counts as HIGH (fail closed), and deterministic rails catch composed shell threats such as fetch-to-exec that no single token reveals
file: `openhands-sdk/openhands/sdk/security/ensemble.py`
> If a child analyzer raises an exception, it contributes HIGH
>     (fail-closed, logged). This prevents a broken analyzer from silently
>     degrading safety.
file: `openhands-sdk/openhands/sdk/security/defense_in_depth/policy_rails.py`
> Some threats are structural, not lexical: ``curl ... | command`` is
> dangerous because of the *combination* of fetch + pipeline consumer, not
> because either token is dangerous alone.
file: `openhands-sdk/openhands/sdk/security/defense_in_depth/policy_rails.py`
> v1 ships three rails: fetch-to-exec, raw-disk-op, catastrophic-delete.

### 7. technique: Stuck detection scans the last 20 events since the user's message for repeated action-observation (4), action-error (3), monologue (3) and alternating (6) patterns, nudging once per error
file: `openhands-sdk/openhands/sdk/conversation/stuck_detector.py`
> MAX_EVENTS_TO_SCAN_FOR_STUCK_DETECTION: int = 20
file: `openhands-sdk/openhands/sdk/conversation/types.py`
> default=4, ge=1, description="Threshold for action-observation loop detection"
file: `openhands-sdk/openhands/sdk/conversation/types.py`
> default=3, ge=1, description="Threshold for action-error loop detection"
file: `openhands-sdk/openhands/sdk/conversation/types.py`
> default=3, ge=1, description="Threshold for agent monologue detection"
file: `openhands-sdk/openhands/sdk/conversation/types.py`
> default=6, ge=1, description="Threshold for alternating pattern detection"

### 8. finding: Across 433 SWE-Bench Verified conversations (39,870 events), tool observations were 47.8% of events but 78.0% of storage; full recovery took ~5ms at the median 82 events
file: `scripts/event_sourcing_benchmarks/README.md`
> | ObservationEvent | 19,065 | 47.8% | 177.1MB | 78.0% | 9.51KB |
file: `scripts/event_sourcing_benchmarks/README.md`
> ObservationEvents (tool outputs) account for 78% of storage despite being only 48% of events by count.
file: `scripts/event_sourcing_benchmarks/README.md`
> At the median conversation size (82 events), recovery completes in ~5ms. At the largest observed conversation (358 events), recovery completes in under 20ms.
file: `scripts/event_sourcing_benchmarks/README.md`
> We extract real event payloads from 433 SWE-Bench Verified evaluation conversations (39,870 total events) and replay them through the SDK's production I/O code path on a local machine.
limits: one SWE-Bench Verified run (SDK commit `cfe52af`, `litellm_proxy` backend, max 500 iterations); latency re-executed on one local machine because the SDK does not instrument persist or replay timing internally; persist latency sampled from 29 conversations.

### 9. instance: Behavior tests (separate from task tests) check how an agent works, such as no premature implementation or over-verification, on real repos pinned before the fix, judged by an LLM with judge cost tracked (unmeasured)
file: `.agents/skills/write-behavior-test.md`
> **Behavior Tests (b*.py)** - OPTIONAL tests that verify proper behavior:
> - Focus: Does the agent follow best practices and system guidelines?
> - Example: Don't implement when asked for advice, don't over-verify, avoid redundant files
file: `.agents/skills/write-behavior-test.md`
> 5. **Leverage LLM Judges**
>    - Use `judge_agent_behavior()` for subjective evaluations
>    - Provide clear evaluation criteria in the judge prompt
>    - Track judge usage costs: `self.add_judge_usage(prompt_tokens, completion_tokens, cost)`

### 10. instance: The built-in code-explorer sub-agent gets the full terminal tool and is kept read-only only by its prompt, not by tool restriction (unmeasured)
file: `openhands-tools/openhands/tools/preset/subagents/code_explorer.md`
> tools:
>   - terminal
file: `openhands-tools/openhands/tools/preset/subagents/code_explorer.md`
> You are a codebase exploration specialist. Your sole interface is the
> terminal — use it to run read-only shell commands. You never create, modify,
> or delete files.
