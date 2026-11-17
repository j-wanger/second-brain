---
repo: surge-ai__handbook
url: https://github.com/surge-ai/handbook
commit: 374bc876ba008169e0dc30c1a751859d525cedc4
studied: 2026-11-16
files_read: [README.md, agent_harness/README.md, agent_harness/src/agent_harness/openhands_agent.py, agent_harness/src/agent_harness/openhands_runner.py, agent_harness/src/agent_harness/sop_verifier.py, tasks/hr_crestwood_university_79786c46/task.toml, tasks/hr_crestwood_university_79786c46/system_prompt.md, tasks/hr_crestwood_university_79786c46/instruction.md, tasks/hr_crestwood_university_79786c46/tests/test.sh, tasks/hr_crestwood_university_79786c46/tests/rubrics.json, docker/packages/mcp_proxy/mcp_proxy/commands/mcp.py, docker/packages/core/core/tools/sandbox.py, docker/packages/core/core/tools/read_file.py, docker/packages/core/core/server.py, docker/packages/handbook/handbook/server.py, docker/packages/read_file_safe/read_file_safe/core.py]
---
A sample (3 of the full set) of HANDBOOK.md, a benchmark for long-context agentic instruction following in simulated enterprise jobs (mock email, Slack, Jira, calendar, files behind an MCP proxy), plus the OpenHands-based harness and per-rubric Python verifiers used to score it.

## Items

### 1. idea: To stop agents pattern-matching memorized policy, give every benchmark task its own variant of the policy document with changed rules and thresholds
file: `README.md`
> These policies are written by experts adapting real industry guidelines and are explicitly designed to resist memorization. We created 10 unique base handbooks; every task then modifies its base into a distinct document by changing specific rules and thresholds. Because no two tasks share the same policy, models cannot pattern-match their way through the benchmark.

### 2. finding: No frontier model succeeds on more than 25% of HANDBOOK.md tasks; leaderboard configuration is four runs per task
file: `README.md`
> No frontier model succeeds on more than 25% of tasks.
file: `README.md`
> To match the configuration used in the leaderboard, obtain the full task set
> and run it with four runs per task:
limits: no model names, task count or per-model numbers in the repo (leaderboard and blog are external); only 3 sample tasks are included here; agent capped at 200 tool calls per run.

### 3. technique: Grading is a list of rubric items, each with its own executable verify() over the final file and service state, typed expected_output or incorrect_behavior (checks that forbidden actions were not taken); reward is the mean rubric score
file: `tasks/hr_crestwood_university_79786c46/tests/rubrics.json`
> "rubric_text": "In `jira_state.json`, exactly one issue with summary containing 'ONBOARD-Ellis' must exist, and no issue with summary containing 'ONBOARD-Mendez' must exist.",
file: `agent_harness/src/agent_harness/sop_verifier.py`
> def _run_one(rubric: dict[str, Any], external_services_path: Path) -> dict[str, Any]:
file: `agent_harness/src/agent_harness/sop_verifier.py`
> output = {
>         "passed": passed == total,
>         "rubrics_passed": passed,
>         "rubrics_total": total,
>         "score": average_score,
>         "rubric_results": results,
>     }

### 4. technique: Grader-only tools (export_state/import_state for state snapshots) stay callable through the MCP proxy but are stripped from tools/list so the agent cannot discover them
file: `docker/packages/mcp_proxy/mcp_proxy/commands/mcp.py`
> # Sentinel tag used to mark proxy-level tools that must be callable but hidden
> # from tools/list — the proxy aggregate export_state / import_state are
> # infrastructure for the grading harness, not for agents to discover and use.
> HIDDEN_FROM_LISTING_TAG = "mcp_proxy:hidden_from_listing"
file: `docker/packages/mcp_proxy/mcp_proxy/commands/mcp.py`
> return [t for t in tools if HIDDEN_FROM_LISTING_TAG not in (t.tags or set())]

### 5. technique: Tool server runs as root but every agent command drops to an unprivileged uid at one chokepoint, failing closed if the target uid is unset; harness env vars are scrubbed from the agent's shell
file: `docker/packages/core/core/tools/sandbox.py`
> agent-facing command (``bash``/file tools) MUST
>     therefore drop to ``SETUID``/``SETGID`` itself — a command left running as
>     root is a sandbox escape (it could read ``/app``, the grading data, the
>     venv, ``/__modal``).
file: `docker/packages/core/core/tools/sandbox.py`
> * **Root, env vars missing/partial**: raise. Fail closed rather than exec
>       the agent's command as root.
file: `docker/packages/core/core/tools/sandbox.py`
> _AGENT_ENV_DROP_PREFIXES = ("HANDBOOK_", "BUNDLE")

### 6. technique: Harness lifts OpenHands' 50K-character tool-result truncation to 1,000,000 characters so long PDFs and sheets survive, and relies on an LLM summarizing condenser (separate metrics) when context overflows
file: `agent_harness/src/agent_harness/openhands_runner.py`
> # The SDK truncates tool results at 50K characters. That can cut off large PDFs and sheets.
> # A 1,000,000-character cap preserves realistic reads while protecting the context window
> # from unusually large output.
> TOOL_OBSERVATION_CHAR_LIMIT = 1_000_000
file: `agent_harness/src/agent_harness/openhands_runner.py`
> # The SDK summarizes old turns after a context overflow and retries. A separate
>     # LLM instance keeps condenser metrics distinct.

### 7. technique: File reads are paged by byte offset with a 200_000-byte default limit and a next_offset to continue
file: `docker/packages/read_file_safe/read_file_safe/core.py`
> DEFAULT_READ_LIMIT_BYTES = 200_000
file: `docker/packages/core/core/tools/read_file.py`
> description="Byte offset to start reading from. Use 0 for the beginning or a previous call's next_offset to continue.",

### 8. technique: Runs that end in a provider or transport error are raised as trial exceptions rather than scored, so infra failures are not averaged into results; agent loop capped at 200 tool calls and 10 minutes per model call
file: `agent_harness/src/agent_harness/openhands_agent.py`
> # Surface genuine agent-loop errors as a trial exception so broken runs
>         # aren't averaged into results.
file: `agent_harness/src/agent_harness/openhands_agent.py`
> MAX_TOOL_CALLS = 200
file: `agent_harness/src/agent_harness/openhands_runner.py`
> # Allow 10 minutes per model call. OpenHands defaults to 300 seconds, and LiteLLM does
>     # not retry its timeout, so slow proxy calls otherwise drop valid trials.
