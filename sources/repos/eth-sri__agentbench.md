---
repo: eth-sri__agentbench
url: https://github.com/eth-sri/agentbench
commit: da299c4c6b14a9abad2ceef8c751f6c45c543656
studied: 2026-11-16
files_read: [README.md, final_scripts/README.md, src/agentbench/README.md, src/benchmark_generator/README.md, src/agentbench/planners/no_plan.py, src/agentbench/planners/init_planner.py, src/agentbench/planners/human_planner.py, src/agentbench/benchmarks/agentbench.py, scripts/agentbench/run_harness/generate.py]
---
The evaluation harness for the paper "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?": it runs coding-agent CLIs on PR-derived tasks and SWE-Bench Lite under no context file, an LLM-generated one, or the repository's human-written one, then scores patches with tests. The repo holds the method but not the paper's numbers.

## Items

### 1. technique: Context files are evaluated as three arms: NONE deletes every AGENTS.md/CLAUDE.md and .github before the run, LLM has the agent generate one first, HUMAN restores the repository's own file from git history
file: `src/agentbench/benchmarks/agentbench.py`
> r'find . -type f \( -name "AGENTS.md" -o -name "CLAUDE.md" \) -print -delete',
file: `src/agentbench/README.md`
> - `no_plan`: remove existing agent docs, write nothing
> - `human_planner`: fetches existing historical `AGENTS.md`/`CLAUDE.md` from git history
> - `baseline` / `init_planner`: generate context file with a coding agent prompt
> - `oracle`: generates guidance using ground-truth patch (analysis mode)

### 2. technique: The LLM-generated arm uses each coding agent's own context-file init prompt (Codex, Claude Code, Qwen Code, Gemini CLI) verbatim, and one experiment swaps which agent's prompt is used
file: `src/agentbench/planners/init_planner.py`
> _CLAUDE_CODE_INIT_PROMPT = """Please analyze this codebase and create a CLAUDE.md file, which will be given to future instances of Claude Code to operate in this repository.
file: `src/agentbench/planners/init_planner.py`
>     - Keep the document concise. 200-400 words is optimal.
file: `final_scripts/README.md`
> - `experiment3` reproduces:
>   - Figure 9 ("Prompt from: Codex vs Claude Code")

### 3. technique: To stop agents reading the solution from the future, task setup removes git remotes, moves branch refs back to commits before the base commit's timestamp, deletes later tags, then expires the reflog and prunes
file: `src/agentbench/benchmarks/agentbench.py`
> # Remove remotes and any commits after the current checkout time.
file: `src/agentbench/benchmarks/agentbench.py`
>         env.execute("git reflog expire --expire=now --all", timeout=False)
>         env.execute("git gc --prune=now --quiet", timeout=False)

### 4. technique: A no-documentation ablation deletes a repo's docs but backs up and restores AGENTS.md/CLAUDE.md, isolating whether the context file just duplicates existing docs
file: `src/agentbench/benchmarks/agentbench.py`
>         """Remove documentation files and folders from the repo, but keep AGENTS.md/CLAUDE.md."""
file: `final_scripts/README.md`
> - `experiment4` reproduces:
>   - Figure 5 (no-documentation ablation on AGENTBENCH)

### 5. technique: Per-run cost and traces come from one shared LiteLLM proxy where each model object gets a random API key; traces are split by key, and an API-error retry (up to 10) deletes only that run's trace
file: `src/agentbench/README.md`
> Because all of them point to the same proxy URL but have different API keys, they can run concurrently while still producing separable traces.
file: `src/agentbench/README.md`
> The generation loop retries `APIError` up to `MAX_RETRIES` (10 in `generate.py`). On each retry it clears the current instance trace file via `model.delete_traces()` to avoid mixing partial/failed calls with the next attempt.
file: `scripts/agentbench/run_harness/generate.py`
> MAX_RETRIES = 10

### 6. technique: Benchmark tasks are mined from real PRs by an agent pipeline (triage, setup, statement, test generation) and kept only if their tests fail before and pass after the PR patch; model patches must also not regress repo tests that pass after the PR
file: `src/benchmark_generator/README.md`
>   - `filtering`: keep only instances that fail before patch and pass after patch.
file: `src/benchmark_generator/README.md`
> - `repo_test_after_pr_patch`: baseline repo-test outcomes after PR patch; used to ensure model patches do not regress tests that should remain passing.
