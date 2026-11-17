---
repo: omnara-ai__omnara
url: https://github.com/omnara-ai/omnara
commit: e5c30951ce8a927c852c4721c4a3861cc843de36
studied: 2026-11-16
files_read: [README.md, docs/README.md, skills/setup-omnara-agent/SKILL.md, internal/compaction/prompts.go, internal/compaction/planner.go, internal/compaction/excerpt.go, internal/compaction/runner_candidate.go, internal/compaction/runner_failure.go, internal/modelcontext/reducers.go, internal/modelcontext/budget.go, internal/modelcontext/deferred_tools.go, internal/modelcontext/prompt.go, internal/agentconfig/compiler.go, internal/toolpermission/modes.go, internal/modelretry/policy.go, internal/executionpolicy/policy.go, internal/toolcatalog/subagent_tools.go]
---
Omnara is a self-hostable managed agent platform (Go server plus workers) that runs model-agnostic agent loops over a Postgres event log, with tools, machines, permissions, subagents and context compaction.

## Items

### 1. technique: Compaction writes an append-only cumulative checkpoint: the summarizer merges the prior checkpoint with newly closed events into a fixed Goal/Instructions/Progress/Artifacts/Next Steps structure, keeping omission warnings with event IDs.
file: `internal/compaction/prompts.go`
>		"The summary will be stored as an append-only checkpoint and supplied to a future model call as continuation state.",
>		"Summarize state only. Do not continue the task, answer the user, call tools, expose hidden reasoning, or invent facts.",
>		"Preserve any warnings that source details were omitted, along with their event IDs or ranges. " +
>			"Do not infer omitted content or claim it is available in this summary.",
>		"Merge the earlier checkpoint with the newly closed events. Newer instructions and decisions supersede conflicting older ones; " +

### 2. technique: Compaction keeps a verbatim recent tail sized at a quarter of usable input tokens, capped at 20_000, and only cuts at boundaries that do not split atomic groups (tool call/result) and preferably end whole turns.
file: `internal/compaction/planner.go`
>const maxRecentTailTargetTokens = 20_000
>
>func RecentTailTargetTokens(usableInputTokens int) int {
>	if usableInputTokens <= 0 {
>		return 0
>	}
>	recentTailTargetTokens := usableInputTokens / 4
>	if recentTailTargetTokens > maxRecentTailTargetTokens {
>		return maxRecentTailTargetTokens
>	}
>	return recentTailTargetTokens
>}
file: `internal/compaction/planner.go`
>	safeEnds := safeCompactionSourceEnds(input.Events, input.AtomicGroups)
>	if retainFrom := wholeTurnRetainFrom(input, safeEnds); retainFrom > 0 {
>		return retainFrom, true, nil
>	}

### 3. technique: A compaction summary is rejected unless it saves at least a tenth of the source tokens; summary output is capped at min(16_384, half the context window) and a max-tokens stop is treated as a retryable truncation.
file: `internal/compaction/runner_failure.go`
>	requiredSourceSavings := sourceTokens / 10
>	if requiredSourceSavings < 1 {
>		requiredSourceSavings = 1
>	}
>	if uncompactedTokens > 0 &&
>		summaryTokens < uncompactedTokens &&
>		uncompactedTokens-summaryTokens >= requiredSourceSavings {
>		return nil
>	}
>	return summaryNotReducedError()
file: `internal/compaction/runner_failure.go`
>const preferredSummaryOutputTokens = 16_384
file: `internal/compaction/runner_failure.go`
>	policy.MaxOutputTokens = min(preferredSummaryOutputTokens, capabilities.ContextWindowTokens/2)

### 4. technique: When the compaction source is over budget, per-event excerpts shrink by halving, starting at 32_768 bytes and stopping at 256 bytes, and the omission is flagged so the summary can carry it.
file: `internal/compaction/excerpt.go`
>const (
>	initialSourceExcerptBytes = 32_768
>	minimumSourceExcerptBytes = 256
>)
file: `internal/compaction/excerpt.go`
>		next = *excerptBytes / 2

### 5. technique: Large tool output is reduced to a head-and-tail preview (three quarters head, one quarter tail) with an inline marker of omitted bytes and metadata recording original and omitted sizes.
file: `internal/modelcontext/reducers.go`
>	headBytes := limit * 3 / 4
>	tailBytes := limit - headBytes
>	headEnd := validUTF8PrefixEnd(parts, headBytes)
>	tailStart := validUTF8SuffixStart(parts, len(parts)-tailBytes)
>	omittedBytes := tailStart - headEnd
>	preview := string(parts[:headEnd]) +
>		"\n[... omitted " + strconv.Itoa(omittedBytes) + " bytes from completed tool output ...]\n" +
>		string(parts[tailStart:])

### 6. technique: Usable input is context minus output reserve minus a safety margin of 1/20 of the window, floored at 1_024 tokens (for windows of 4_096 or more) and capped at 8_192.
file: `internal/modelcontext/budget.go`
>	usable := w.ContextTokens - w.OutputReserveTokens - w.SafetyMarginTokens
file: `internal/modelcontext/budget.go`
>	margin := contextTokens / 20
>	if contextTokens >= 4_096 && margin < 1_024 {
>		margin = 1_024
>	}
>	if margin > 8_192 {
>		margin = 8_192
>	}

### 7. technique: Tools and whole MCP servers can be marked deferred: their definitions stay out of the request until a tool search loads them, and the token estimate drops deferred definitions not yet loaded.
file: `internal/modelcontext/budget.go`
>// EstimatePreparedRequest replaces inline base64 with the adapter's media-token estimate
>// and drops deferred tool definitions that no tool_reference has loaded into context.
file: `internal/agentconfig/compiler.go`
>	for _, server := range source.MCP {
>		if server.Deferred {
>			return true
>		}

### 8. technique: Subagent tool descriptions encode the contract: clean context so the task must be self-contained, results arrive asynchronously as messages, never guess a pending result, relay what matters to the user, do not poll.
file: `internal/toolcatalog/subagent_tools.go`
>		"configuration and `profile` keys use another agent profile. The subagent starts with a clean context, so " +
>		"`task` must be complete and self-contained. Returns immediately with the subagent's id. It runs in the " +
>		"background and its final answer arrives later as a message from it; read_agent shows its progress. Never " +
>		"guess or predict a pending subagent's result. Its answer is not shown to the user, so relay what matters. " +
file: `internal/toolcatalog/subagent_tools.go`
>		"name, key, state, and last activity. agent_id is the address for the other subagent tools. Subagent " +
>		"results arrive as messages, so do not poll this to check progress."

### 9. technique: System-prompt guidance is assembled only for tools actually present, and long-running commands notify the agent on exit instead of being polled.
file: `internal/modelcontext/prompt.go`
>	if HasTool(specs, toolcatalog.ToolNameRunCommand) {
>		guidance = append(guidance,
>			"When a daemon-backed machine is attached, use `run_command` to start commands and persist useful work in files. "+
>				"A command still running when `run_command` returns sends you a message when it ends, so do not poll it "+

### 10. technique: Each tool gets one of three permission modes (always allow, always ask before each call, always deny), set per tool in the agent config.
file: `internal/toolpermission/modes.go`
>	ModeAlwaysAllow = "always_allow"
>	ModeAlwaysAsk   = "always_ask"
>	ModeAlwaysDeny  = "always_deny"

### 11. technique: Model calls retry at most 8 times per operation, waiting the larger of local backoff and the provider's retry-after; a tool call cut off mid-run is recorded as having an unknown external outcome rather than replayed silently.
file: `internal/executionpolicy/policy.go`
>	MaxModelCallRetriesPerOperation = 8
file: `internal/executionpolicy/policy.go`
>	InterruptedToolMessage          = "Tool call was interrupted; its external outcome is unknown."
file: `internal/modelretry/policy.go`
>	decision.RetryDelay = backoff(attempt.Number, contextID)
>	if providerRetryDelay > decision.RetryDelay {
>		decision.RetryDelay = providerRetryDelay
>	}
