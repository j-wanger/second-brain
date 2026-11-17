---
repo: ControllableModel__SWE-Skills-Bench
url: https://github.com/ControllableModel/SWE-Skills-Bench
commit: 4d3450d9216a590a8726fcb3604b5143daca776b
studied: 2026-11-16
files_read: [README.md, docs/prompts/task_generation_prompt.md, docs/prompts/test_generation_prompt.md, src/utils/infra_errors.py, scripts/traj_healthcheck.py, scripts/build_final_results.py, src/proxy/claude_code_proxy.py, src/evaluator/unit_test_runner.py, config/benchmark_config.yaml, results/final_results/claude__haiku-4-5_cells.csv]
---
SWE-Skills-Bench is a paired benchmark (paper arXiv:2603.15401) that runs coding-agent CLIs (Claude Code, Codex) on real repositories with and without a curated SKILL.md for the task, scoring each run by the pass rate of hidden tests, to measure whether skill documents improve agents.

## Items

### 1. finding: Injecting a matched SKILL.md gives no systematic gain: across 4 agent x model configurations (980 skill-requirement pairs each, 7840 cells), paired deltas range from -0.29 to +0.76 pp, all within +/-1pp.
file: `README.md`
> | Claude Code x Haiku 4.5 | 74.2 | 74.5 | +0.26 |
> | Claude Code x Kimi-K2.6 | 78.5 | 79.2 | +0.64 |
> | Codex x GPT-5.4-mini    | 76.0 | 76.7 | +0.76 |
> | Codex x Kimi-K2.6       | 77.6 | 77.3 | -0.29 |
file: `README.md`
> All four configurations fall within +/-1pp. **Injecting the skill gives no systematic gain.**
file: `README.md`
> Mean test pass rate (%) over the 980 (skill, requirement) pairs of each configuration.
> All 7840 cells pass the infra-clean gate (see [Validity](#validity-the-infra-clean-gate)).
file: `README.md`
> 98 skills x 10 requirements x 2 modes = **1960 cells per agent x model configuration**.
limits: one run per cell (latest valid report counted, no seeds or repeats stated); skill invoked explicitly by slash command, not discovered; requirement documents and hidden tests were LLM-generated from each SKILL.md; timeouts counted as score 0; small/cheap models only (Haiku 4.5, Kimi-K2.6, GPT-5.4-mini); reported numbers produced on enroot, not the provided Docker backend. Per-cell deltas swing widely in both directions (see item 2), so the near-zero mean averages large positive and negative effects.

### 2. finding: Per-cell skill effects are large and two-signed even within one skill: in the Claude Code x Haiku configuration, add-uint-support moves +75.00 pp on one requirement and -63.10 pp on another; most cells show 0.00 change.
file: `results/final_results/claude__haiku-4-5_cells.csv`
> add-uint-support,batch1,25.00,100.00,75.00
file: `results/final_results/claude__haiku-4-5_cells.csv`
> add-uint-support,batch8,86.80,23.70,-63.10
file: `results/final_results/claude__haiku-4-5_cells.csv`
> add-admin-api-endpoint,batch9,70.00,70.00,0.00
limits: single trial per cell, so run-to-run variance and skill effect are not separated; rows chosen by me from one configuration's CSV, not a statistic the authors report.

### 3. idea: An agent eval score is only valid if the harness did not fail: infrastructure errors (unresolved slash command, unreachable API, rate limit, missing tool, OOM, lost container) produce a score of 0 indistinguishable from a model failure, so they must be detected, excluded and re-run, never counted.
file: `README.md`
> A score does not by itself mean the run was valid. A run that dies at turn 0 (gateway down,
> slash command not registered, missing tool, OOM, ...) still gets a syntactically valid score of
> 0, which looks exactly like a model failure.
file: `src/utils/infra_errors.py`
> A cell's result is only valid if ZERO infra errors occurred during the run.
> Everything here is an error of OUR harness/environment — never of the model —
> so an affected run must be re-run (or the env fixed first), NEVER scored.

### 4. technique: A single infra-error classifier with regexes over the first bytes of the agent log and over eval output, restricted to an allowlist of required binaries to avoid false refusals; timeouts are deliberately counted as failures rather than re-run.
file: `src/utils/infra_errors.py`
> LOG_HEAD_CLASSES = (
>     ("unknown_command", re.compile(r"^Unknown command: /")),
>     ("api_unreachable", re.compile(r"^API Error: Unable to connect to API")),
> )
file: `src/utils/infra_errors.py`
> NOTE 'timeout' is deliberately NOT an infra class: by project policy a run that
> exceeds the raised cap is COUNTED as failed (score 0), not re-run forever.
file: `src/utils/infra_errors.py`
>     # harmless probe noise from build scripts — e.g. bun's build:debug greps
>     # for `docker` and prints "docker: not found" on every run while the real
>     # failure is elsewhere (2026-07-26: 13 jsc cells mis-blamed this way).

### 5. finding: An audit found 63 cells where the skill slash command failed to resolve, the agent did no work, and the run scored a fake near-0 against the untouched repo; redirecting stdin from /dev/null made skill resolution reliable (5/5 vs flaky).
file: `src/proxy/claude_code_proxy.py`
>         # command fails to resolve, the CLI prints "Unknown command: /<id>" and
>         # exits without doing ANY work; scoring that run yields a fake ~0
>         # against the initial repo (2026-07-26 audit: 63 such cells). Must be
file: `src/proxy/claude_code_proxy.py`
>             # the /skill-id slash-command resolution races and intermittently fails
>             # ("Unknown command: /skill-id" -> agent dies). With </dev/null the skill
>             # resolves reliably (verified 5/5 vs flaky). Essential for skill_mode=one.
limits: 5 trials for the stdin fix; audit count from one date (2026-07-26); scores were superseded by re-runs per scripts/build_final_results.py.

### 6. technique: A trajectory health check scans the newest transcripts for red flags (unknown slash command, zero assistant turns, no tool calls, API errors, all-empty responses) to tell healthy runs from garbage during a sweep.
file: `scripts/traj_healthcheck.py`
>   - UNKNOWN-CMD : "Unknown command: /skill" in the first user msg -> /skill-id failed to register
>   - 0-TURN-DONE : trajectory finished (has eval report) but 0 assistant turns -> agent died at start
>   - NO-TOOLS    : >0 turns but never called a tool -> likely chatter / no real work
>   - API-ERROR   : api_error / overloaded / 5xx / "Connection error" in the output log
>   - EMPTY-RESP  : assistant turns but every one had empty content -> gateway dropped content (CCR bug)

### 7. technique: Benchmark tasks are generated from the skill document under an instruction not to leak its methods, and hidden tests are generated from the task with a rule to execute code and validate each acceptance criterion rather than keyword-match.
file: `docs/prompts/task_generation_prompt.md`
> 4. **Do not restate or leak** SKILL.md methods, step-by-step guidance, best practices, or implementation patterns.
> 5. The task should naturally require applying the concepts from SKILL.md to be solved correctly, without explicitly mentioning or prescribing them.
file: `docs/prompts/test_generation_prompt.md`
> - **Discriminative Power First**: The purpose of the tests is to distinguish between "the Agent correctly completed the task" and "the Agent simply generated files that appear related."

### 8. technique: Headless agent runs prepend a fixed instruction forbidding plans or clarifying questions and demanding direct file edits, and (skill arm) put the skill slash command at position 0 of the prompt; reserved names are aliased so they do not hit a built-in command.
file: `src/proxy/claude_code_proxy.py`
>             "INTERNAL_INSTRUCTION: DO_NOT_ASK_OR_PLAN\n"
>             "You MUST directly modify files in the repository under the workspace to implement the task.\n"
>             "Do NOT output a design plan or ask clarifying questions.\n"
file: `src/proxy/claude_code_proxy.py`
>             # Reserved names (e.g. security-review) are installed under an alias
>             # in the container so the slash doesn't resolve to a BUILT-IN command
>             # (the built-in /security-review runs `git diff origin/HEAD...`,
>             # fatals, and poisons the run at turn 0).
