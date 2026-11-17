---
repo: openai__symphony
url: https://github.com/openai/symphony
commit: be10a1b79df723d6d7612b5651c8522704dafb2e
studied: 2026-11-16
files_read: [README.md, SPEC.md, elixir/README.md, elixir/WORKFLOW.md, elixir/AGENTS.md, elixir/docs/token_accounting.md, elixir/lib/symphony_elixir/agent_runner.ex, elixir/lib/symphony_elixir/orchestrator.ex, elixir/lib/symphony_elixir/codex/app_server.ex, elixir/lib/symphony_elixir/prompt_builder.ex]
---
A language-neutral spec plus Elixir reference implementation of a daemon that polls an issue tracker, creates an isolated workspace per issue, and runs a Codex coding-agent session per issue until the ticket reaches a handoff state.

## Items

### 1. technique: Within one worker run, follow-up turns reuse the same agent thread with a short continuation prompt instead of resending the task; tracker state is re-checked after each turn, capped by max_turns (20 here).
file: `elixir/lib/symphony_elixir/agent_runner.ex`
> - This is continuation turn ##{turn_number} of #{max_turns} for the current agent run.
> - Resume from the current workspace and workpad state instead of restarting from scratch.
> - The original task instructions and prior turn context are already present in this thread, so do not restate them before acting.
file: `elixir/WORKFLOW.md`
> agent:
>   max_concurrent_agents: 10
>   max_turns: 20

### 2. technique: Tracker tools run host-side with the credential; the adapter declares secret env var names, which the launcher strips (local port env) or `unset`s (remote) before starting the agent, so the agent never sees the token.
file: `elixir/lib/symphony_elixir/codex/app_server.ex`
> defp tracker_secret_unset_command(dynamic_tool_binding) do
>     case dynamic_tool_binding.secret_environment_names |> valid_environment_names() do
>       [] -> nil
>       names -> "unset " <> Enum.join(names, " ")
>     end
>   end
file: `SPEC.md`
> - The runtime MUST execute advertised tool calls host-side with the active adapter configuration and
>   MUST NOT require the coding-agent child process to read raw tracker tokens from disk or
>   environment.

### 3. technique: Two retry delays: a clean exit schedules a 1000 ms continuation check; failures back off as min(10000 * 2^(attempt-1), max_retry_backoff_ms), default cap 300000 ms.
file: `elixir/lib/symphony_elixir/orchestrator.ex`
> @continuation_retry_delay_ms 1_000
>   @failure_retry_base_ms 10_000
file: `SPEC.md`
> - Normal continuation retries after a clean worker exit use a short fixed delay of `1000` ms.
> - Failure-driven retries use `delay = min(10000 * 2^(attempt - 1), agent.max_retry_backoff_ms)`.
> - Power is capped by the configured max retry backoff (default `300000` / 5m).

### 4. technique: Every tick the orchestrator kills runs whose event stream has been silent longer than stall_timeout_ms, and stops runs whose ticket left active state, using the external tracker as the source of truth.
file: `elixir/lib/symphony_elixir/orchestrator.ex`
> defp reconcile_stalled_running_issues(%State{} = state) do
>     timeout_ms = Config.settings!().codex.stall_timeout_ms
file: `SPEC.md`
> - If `elapsed_ms > codex.stall_timeout_ms`, terminate the worker and queue a retry.
file: `SPEC.md`
> - If tracker state is terminal: terminate worker and clean workspace.

### 5. technique: The prompt template is rendered strictly: an unknown variable or filter fails the run attempt rather than producing a silently degraded prompt.
file: `elixir/lib/symphony_elixir/prompt_builder.ex`
> @render_opts [strict_variables: true, strict_filters: true]
file: `SPEC.md`
> - Unknown variables MUST fail rendering.
> - Unknown filters MUST fail rendering.

### 6. technique: A tool call the runtime does not support gets a structured failure result and the session continues, so the agent is not left stalled waiting on a tool.
file: `elixir/lib/symphony_elixir/codex/app_server.ex`
> event =
>       case result do
>         %{"success" => true} -> :tool_call_completed
>         _ when is_nil(tool_name) -> :unsupported_tool_call
>         _ -> :tool_call_failed
>       end
file: `SPEC.md`
> - If the agent requests a dynamic tool call that is not supported, return a tool failure response
>   using the targeted protocol and continue the session.
> - This prevents the session from stalling on unsupported tool execution paths.

### 7. technique: Token accounting uses absolute cumulative totals (`total_token_usage`, `tokenUsage.total`) and diffs them against the last seen total; incremental `last_token_usage` is ignored, avoiding double counting.
file: `elixir/lib/symphony_elixir/orchestrator.ex`
> ["params", "msg", "info", "total_token_usage"],
file: `SPEC.md`
> - Ignore delta-style payloads such as `last_token_usage` for dashboard/API totals.
> - Extract input/output/total token counts leniently from common field names within the selected
>   payload.
> - For absolute totals, track deltas relative to last reported totals to avoid double-counting.

### 8. instance: The agent's durable progress memory is one persistent tracker comment (the workpad) holding plan, acceptance criteria, validation and notes, reconciled at the start of every run. (unmeasured)
file: `elixir/WORKFLOW.md`
> - Treat a single persistent Linear comment as the source of truth for progress.
> - Use that single workpad comment for all progress and handoff notes; do not post separate "done"/summary comments.
file: `elixir/WORKFLOW.md`
> 3.  Immediately reconcile the workpad before new edits:
>     - Check off items that are already done.

### 9. instance: Agent prompt and runtime policy live in a repo-owned WORKFLOW.md (YAML front matter plus prompt body), versioned with the code it governs. (unmeasured)
file: `SPEC.md`
> - It keeps the workflow policy in-repo (`WORKFLOW.md`) so teams version the agent prompt and runtime
>   settings with their code.

### 10. idea: Treat tracker data, repo contents, prompt inputs and tool arguments as untrusted even inside a normal workflow; harden the harness by shrinking tools, credentials, paths and network to the minimum the workflow needs.
file: `SPEC.md`
> implementations SHOULD NOT assume that tracker data, repository contents, prompt inputs, or tool
> arguments are fully trustworthy just because they originate inside a normal workflow.
file: `SPEC.md`
> - Reducing the set of client-side tools, credentials, filesystem paths, and network destinations
>   available to the agent to the minimum needed for the workflow.

### 11. instance: Unattended runs must never stall on approval or user-input requests; the reference posture auto-approves commands and file changes and treats user-input-required as a failure. (unmeasured)
file: `SPEC.md`
> - Approval requests and user-input-required events MUST NOT leave a run stalled indefinitely. An
>   implementation MAY either satisfy them, surface them to an operator, auto-resolve them, or
>   fail the run according to its documented policy.
file: `SPEC.md`
> - Auto-approve command execution approvals for the session.
> - Auto-approve file-change approvals for the session.
> - Treat user-input-required turns as hard failure.
