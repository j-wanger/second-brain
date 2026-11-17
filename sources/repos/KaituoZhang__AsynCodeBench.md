---
repo: KaituoZhang__AsynCodeBench
url: https://github.com/KaituoZhang/AsynCodeBench
commit: 2a639b049f249e79eb2031876bc06a110be9ac3a
studied: 2026-11-16
files_read: [README.md, docs/ASYNC_MANAGER_PROTOCOL_V1.md, docs/ITERATION_BUDGET_AND_TERMINATION.md, docs/EVALUATION_METRICS.md, docs/RESULT_VALIDITY.md, reproductions/async-swe-agents/core/workspace_isolation.py, reproductions/async-swe-agents/core/control_plane_guard.py, reproductions/async-swe-agents/core/manager.py, reproductions/async-swe-agents/protocols/async_manager/campaign.py, scripts/aggregate_model_task_results.py]
---
A benchmark of 19 repository-level coding tasks run under five single- and multi-agent protocols (single, serial specialists, async private worktrees, read-only manager, intervening manager), scoring when cross-agent producer/consumer dependencies resolve, not only final tests.

## Items

### 1. idea: Final pass/fail hides multi-agent coordination quality; instrument dependency state at checkpoints during the run to see when cross-agent contracts resolve and how much recovery was needed.
file: `docs/EVALUATION_METRICS.md`
> Final pass/fail hides async coordination quality. AsynCodeBench exposes when
> cross-agent dependencies are resolved, whether downstream work proceeds under
> stale or missing producer information, and how much recovery burden is needed
> to reach a passing final repository.

### 2. finding: On cachetools with gpt-5.4-mini all four protocols passed 215/215 tests, but caid_manager cost $1.0728 / 4.66M tokens vs $0.2369 / 0.97M for async_private, needing 8 subagent attempts, 2 merge conflicts, 1 scope violation; async_private showed SAD-proxy = 8.
file: `docs/EVALUATION_METRICS.md`
> For `cachetools + gpt-5.4-mini`, the four current modes all pass final tests:
>
> | Mode | Final tests | Cost | Tokens | ADPR |
> | --- | ---: | ---: | ---: | ---: |
> | single | 215/215 | $0.2723 | 1.38M | 1.0 |
> | serial_specialists | 215/215 | $0.2720 | 1.24M | 1.0 |
> | async_private | 215/215 | $0.2369 | 0.97M | 1.0 |
> | caid_manager | 215/215 | $1.0728 | 4.66M | 1.0 |
file: `docs/EVALUATION_METRICS.md`
> - `async_private` passes final tests but shows stale-dependency evidence:
>   `SAD-proxy = 8` for the typed key dependency view, duplicated producer
>   contract symbols in `func.py`, and undelivered producer-update work.
> - `caid_manager` passes final tests but requires much more recovery:
>   8 subagent attempts, 5 non-merged attempts under the current accounting,
>   2 merge conflicts, 1 scope violation, and manager recovery.
limits: one task, one model, apparently one run per mode; labelled "pre-bundle pilot" that "is not a current official native-harness result table".

### 3. technique: Every specialist tool call passes a pre_tool_use hook that denies file_editor paths outside the private worktree, any mention of the integrated repo, other /workspace paths, and bare `cd ..`.
file: `reproductions/async-swe-agents/core/workspace_isolation.py`
> for value in iter_strings(tool_input):
>     # Block the integrated repository by both canonical path and basename.  The
>     # basename check also catches relative spellings such as ../<repo>.
>     if integrated in value or (integrated_name and integrated_name in value):
>         deny(
>             "Benchmark isolation violation: specialist tools cannot access the "
>             "integrated repository " + integrated + ". Use " + allowed + " instead."
>         )
file: `reproductions/async-swe-agents/core/workspace_isolation.py`
> def build_workspace_guard_hook(
>     worktree_path: str,
>     integrated_repo_path: str,
> ) -> HookConfig:
>     """Block specialist tool calls that escape their private worktree."""
>     return HookConfig(
>         pre_tool_use=[

### 4. technique: A terminal pre-tool hook denies pkill/killall and `kill 1`/`kill -1`, because the agent's shell shares a container with the agent server and pattern kills can take down the control plane.
file: `reproductions/async-swe-agents/core/control_plane_guard.py`
> # The OpenHands agent server and the model's shell share a container.  Pattern-
> # based process termination can therefore kill the Python control plane along
> # with a test command.  Require agents to identify and signal one exact PID.
file: `reproductions/async-swe-agents/core/control_plane_guard.py`
>         if executable in {"pkill", "killall"}:
>             deny(
file: `reproductions/async-swe-agents/core/control_plane_guard.py`
>             if any(target in {"1", "-1"} for target in targets):

### 5. technique: When committing a specialist's worktree, the harness stages only files under the specialist's assigned paths and logs the rest as ignored, so out-of-scope edits never enter integration.
file: `reproductions/async-swe-agents/core/manager.py`
>         if allowed_file_paths:
>             ignored_files = [
>                 path
>                 for path in modified_files
>                 if not self._is_under_assigned_path(path, allowed_file_paths)
>             ]

### 6. technique: Unresolved dependencies are scored as checkpoint count + 1 rather than dropped, so averaging over only resolved cases cannot make a system that solves one easy dependency look strong.
file: `docs/EVALUATION_METRICS.md`
> `unresolved` is a valid failure outcome, not missing data. Do not drop
> unresolved dependencies when computing aggregate statistics. Otherwise, systems
> that solve only one easy dependency and fail the rest can look artificially
> strong when DRS or CAIL is averaged only over resolved cases.
file: `reproductions/async-swe-agents/protocols/async_manager/campaign.py`
>         penalty = total_steps + 1
file: `reproductions/async-swe-agents/protocols/async_manager/campaign.py`
>                 "DRS_normalized_penalized": (drs or penalty) / penalty,

### 7. technique: Results aggregation fails closed: a run enters the official table only if its bundle is valid on six separate eligibility flags; infrastructure failures (provider, context-window, zero tests collected) are rerun, while model failures are kept and never rerun to cherry-pick.
file: `scripts/aggregate_model_task_results.py`
>             if not as_bool(row.get("official_aggregate_eligible")) and not args.allow_ineligible:
>                 raise ValueError(
file: `docs/RESULT_VALIDITY.md`
> 3. do not rerun a valid model failure to select a better trajectory;
> 4. rerun only `invalid` infrastructure/evaluator executions, use a new run ID,
>    and retain the invalid directory or its health record;

### 8. instance: The agent budget is counted in model responses (not tool calls), capped at 100, and the hidden evaluator is deliberately not used as a stopping oracle so evaluation feedback does not leak into the task. (unmeasured)
file: `docs/ITERATION_BUDGET_AND_TERMINATION.md`
> AsynCodeBench measures one iteration as one model response, identified by a
> unique `llm_response_id`. A response may contain multiple tool calls; tool calls
> are not counted as separate iterations.
file: `docs/ITERATION_BUDGET_AND_TERMINATION.md`
> - hard cap: 100 model responses per model-facing agent run;
file: `docs/ITERATION_BUDGET_AND_TERMINATION.md`
> The cap is an upper bound, not a required trajectory length. A capable agent
> that finishes in 18 responses stops at 18. The final evaluator is deliberately
> not used as a continuous stopping oracle: exposing repeated hidden benchmark
> evaluation during coding would change the task and leak evaluation feedback.

### 9. instance: The online manager never writes to the integrated repo or specialist worktrees; it edits a private worktree, and the harness validates, commits and fast-forwards each patch so every change is attributable. (unmeasured)
file: `docs/ASYNC_MANAGER_PROTOCOL_V1.md`
> The manager never writes directly to the integrated repository or specialist
> worktrees. This makes every accepted change attributable to a patch, base
> commit, manager commit, and pair of integration checkpoints.
