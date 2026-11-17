---
repo: iSEngLab__TEBench
url: https://github.com/iSEngLab/TEBench
commit: 5f607183bd9f29b6c740eae76b0489dd0c7556d5
studied: 2026-11-16
files_read: [README.md, identify_evaluation/README.md, baseline/opencode/README.md, baseline/shared_test_update_prompt.py, baseline/claude-code/scripts/batch_claude_runner.py, baseline/opencode/scripts/multi_model_runner.py, update_evaluation/evaluation_orchestrator.py, update_evaluation/modification_effort_calculator.py, modules/diff_filter.py]
---
TEBench is a benchmark and harness for evaluating coding agents (Claude Code, Codex CLI, OpenCode with several backbones) on project-level test evolution: given a commit's production-code change, find and update the tests that are broken, stale or missing.

## Items

### 1. finding: On test identification, seven agent configurations cluster in a 3.7-point F1 band (45.7 to 49.4%); backbone choice contributes about 3.6 F1 points, agent framework only about 1.2.
file: `README.md`
> **Identification (Table 5).** All seven LLM-based configurations cluster within a 3.7-point F1 band overall (45.7 – 49.4%), with backbone variation contributing ≈ 3.6 F1 points and framework variation only ≈ 1.2 points. The bottleneck lies in the inherent task difficulty rather than in any specific configuration.
limits: 314 task instances from 10 Java projects (Defects4J ecosystem); results quoted "from the paper"; tool versions Claude Code v2.1.45, Codex CLI v0.114.0, OpenCode v1.2.16; number of runs per configuration not stated.

### 2. finding: Without an execution-failure signal agents do worst: Test-Stale (tests still pass) averages about 35.8% F1, and all configurations over-predict, with recall exceeding precision by a mean 13.7 points.
file: `README.md`
> Test-Stale is the most challenging type (avg F1 ≈ 35.8%): stale tests still pass on the updated code, so no execution-failure signal is available, and configurations must rely on proactive semantic reasoning. Configurations exhibit a systematic Recall-over-Precision imbalance (mean gap 13.7 points), indicating a shared inductive bias toward over-prediction.
limits: same 314-task setup as item 1; runs per configuration not stated.

### 3. finding: Agents easily produce executable tests (87.7 to 99.2%) but executability exceeds similarity to developer-intended modifications by 33.7 to 48.9 points; composite update scores span 63.6 to 72.3%.
file: `README.md`
> **Update (Table 6).** Composite update scores cluster within an 8.8-point band (63.6 – 72.3%). Executability stays consistently high (87.7 – 99.2%) yet exceeds modification similarity by 33.7 – 48.9 percentage points, indicating that producing executable tests is far easier than producing tests that align with developer intent.
limits: modification similarity is token-level Jaccard against one developer-written ground truth, which the README frames "as a reference for evolution intent rather than as an absolute oracle"; runs per configuration not stated.

### 4. technique: Build agent tasks from real commits by splitting each diff into source and test parts: the agent receives the source-only version (V-0.5) and the developer's full commit (V0) becomes ground truth.
file: `modules/diff_filter.py`
>             for file_diff, file_path in file_diffs:
>                 # Determine file type
>                 if self._is_test_file(file_path):
>                     test_diffs.append(file_diff)
>                 else:
>                     source_diffs.append(file_diff)
file: `README.md`
> - **V-0.5** — only production-code changes applied; test files are left unchanged. This is the state the coding agent sees, simulating the real-world scenario in which a developer has committed code changes but has not yet updated the tests.

### 5. technique: One prompt shared across all agent frameworks, deliberately not varied by task type, with explicit forbidden edits and stop conditions including "no actionable new signal compared with the previous run".
file: `baseline/shared_test_update_prompt.py`
> Stop when any of these holds:
> - Relevant tests now pass AND coverage requirements below are satisfied, OR
> - Remaining failures are clearly unrelated/pre-existing and cannot be resolved without editing `src/main/**`, OR
> - A new verification run shows no actionable new signal compared with the previous run.
file: `baseline/shared_test_update_prompt.py`
>     Keep API compatibility with existing callers.
>     We intentionally do not vary prompt by commit type.

### 6. technique: Headless agent runs for evaluation: each task runs the CLI in its own worktree with permissions skipped, streamed JSON logs, a 1800 s timeout, and changed files read back via git status; parallel models get separate worktree copies.
file: `baseline/claude-code/scripts/batch_claude_runner.py`
>         cmd = [
>             claude_path, '-p', prompt,
>             '--dangerously-skip-permissions',
>             '--output-format', 'stream-json',
>             '--verbose',
>         ]
file: `baseline/claude-code/scripts/batch_claude_runner.py`
>                  timeout: int = 1800, model: str = None):
file: `baseline/opencode/scripts/multi_model_runner.py`
>     """Create an isolated copy of a worktree for a specific model run."""

### 7. technique: Update score gates on full executability: the code scores 0 unless all tests pass, then weights 0.6 coverage overlap plus 0.4 modification similarity; the README instead documents s_exec × (0.3 line + 0.3 branch + 0.4 mod) with 0.5 partial credit.
file: `update_evaluation/evaluation_orchestrator.py`
>         if scores['executability'] < 1.0:
>             scores['overall'] = 0.0
file: `update_evaluation/evaluation_orchestrator.py`
>             scores['overall'] = (
>                 0.6 * scores['coverage_overlap'] +
>                 0.4 * scores['modification_score']
>             )
file: `README.md`
> 0.5  — if compilation succeeds but tests fail
file: `README.md`
> s_update = s_exec × (0.3·s_line + 0.3·s_branch + 0.4·s_mod)   if GT has coverage change
