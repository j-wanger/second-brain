---
repo: zlab-princeton__sweeper-bench
url: https://github.com/zlab-princeton/sweeper-bench
commit: 96f86f2bb28f0de6c302c910aabe7baf3fb90b6a
studied: 2026-11-16
files_read: [README.md, docs/design.md, docs/guide.md, docs/agents.md, src/data.py, src/runtime/prompts/task-templates-browser.md, src/runtime/prompts/task-templates-non-browser.md, src/runtime/prompts/time-budget.md, src/runtime/harnesses/prediction/timed.py, src/runtime/parse_results.py, src/runtime/browser.py, src/runtime/pred_egress.py, src/runtime/allowlist.txt]
---
A benchmark and runner for coding agents that must discover (not just fix) unreported bugs in 200 interactive web apps, with an agentic browser verifier that checks patches against hidden target and preservation workflows.

## Items

### 1. finding: Best of 15 frontier agents solves 59.0% of bug-discovery tasks; given the bug description, agents pass about 96%, so discovery, not repair, is the bottleneck.
file: `README.md`
> The best of 15 frontier agents passes only 59.0% of tasks. If you give agents a description of the bug, they pass about 96%. Finding the bug is the hard part, not fixing it.
file: `README.md`
> SWEeper-Bench tests whether coding agents can find and fix bugs that nobody has reported yet. It has 200 tasks, each built from a real bug fix in a different open-source web app.
limits: 200 tasks; per-agent models and trial counts not stated in the README; verifier is itself an LLM agent (default `gpt-5.6-luna`) and verdicts can be `uncertain`; design doc states the sandbox is not proven adversarially secure and "Do not infer absence of leakage from a passing verdict alone."

### 2. technique: Hidden-test split: the prediction VM receives only id, repo, base commit and the chosen task text; workflows, reference commit and gold patch go only to the evaluation stage.
file: `src/data.py`
> def pred_row(row, level="scoped"):
>     if level not in PREDICTION_LEVELS:
>         level = "scoped"
>     return {
>         "id": row["id"],
>         "repo": row["repo"],
>         "base_commit": row["base_commit"],
>         "task": {level: row["task"][level]},
>     }

### 3. technique: Time-budgeted runs: when the agent exits early it is resumed in the same session with the remaining minutes; after a 300 s grace it gets a forced "submit now" turn capped at 300 s, then the diff is collected.
file: `src/runtime/harnesses/prediction/timed.py`
> def run(harness, command, *, grace_seconds=300, submission_seconds=300):
file: `src/runtime/harnesses/prediction/timed.py`
> prompt = 'Time is up, please submit diff. Stop investigating or expanding the fix. Leave your existing changes in the working tree for patch collection; do not commit. Summarize the changes now. You have at most five minutes to finish. Keep all original task and network restrictions.'
file: `src/runtime/harnesses/prediction/timed.py`
> prompt = f'You must work until {deadline_text}. There are {remaining:.2f} minutes left. Please continue. Check the time using Bash. Keep all original task restrictions; continue useful investigation and validation rather than waiting.'

### 4. technique: Three-valued LLM verifier verdicts (pass/fail/uncertain) that separate infrastructure or malformed-JSON uncertainty (retry the workflow) from a well-formed agent "uncertain" (retry the whole phase on a reset product); exhausted uncertainty never counts as pass.
file: `src/runtime/parse_results.py`
> def hard_uncertain(item: dict[str, Any]) -> bool:
>     """Infrastructure or invalid JSON: retry that workflow without resetting the product."""
file: `src/runtime/browser.py`
> - Use "uncertain" only when the evaluation did not reliably reach or observe the product after reasonable wait/retry because of infrastructure, loading, browser/tooling, or network problems.
file: `docs/design.md`
> | Workflow exception, invalid JSON, or other `hard_uncertain` result | Up to three attempts for that workflow |
> | Valid agent verdict of `uncertain` | Up to three phase attempts, resetting the checkout/product and clearing phase results |

### 5. technique: Agent containers can reach only model-provider hosts through an HTTPS CONNECT proxy with an allowlist; any other host gets 403, and GitHub and package registries are excluded to stop agents looking up known fixes.
file: `src/runtime/pred_egress.py`
> Hosts not in the allowlist get 403. GitHub and package registries stay out.
file: `src/runtime/allowlist.txt`
> # Official provider hosts only. Do not add github.com, package registries, or transit APIs.

### 6. instance: The agent prompt tells it that network failures are final and not to retry, and pushes broad exploratory UI testing rather than stopping at the first patchable issue (unmeasured).
file: `src/runtime/prompts/task-templates-browser.md`
> If a command fails with a network or 403 error, treat that as final: do not retry, switch mirrors, or keep waiting.
file: `src/runtime/prompts/task-templates-browser.md`
> Do not stop after the first issue you can patch; keep exploring other screens and controls in the same area.
