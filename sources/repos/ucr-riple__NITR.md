---
repo: ucr-riple__NITR
url: https://github.com/ucr-riple/NITR
commit: 546dbaa8635931534f2f4d5414e1d5a2c760a7ee
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, HOW_TO_CREATE_CASE.md, docs/design_matrix.md, docs/model_case_pass_matrix.csv, evaluator/003.reuse-existing-code/pipeline.json, cases/003.reuse-existing-code/TASK1.md, submit/submit_common.py, HOW_TO_SUBMIT.md, submit/README.md, CONTRIBUTING.md, docs/cases.md, docs/needle_in_the_repo_case_template.md, docs/004.cv-srp/SPEC.md, submit/backends/opencode_cli.py, submit/backends/claude_cli.py, submit/backends/codex_cli.py, submit/backends/base.py, submit/run_case_evaluator.py, evaluator/run_evaluation_pipeline.py, evaluator/shared/module/baseline_diff_module.py, evaluator/shared/module/frozen_paths_module.py, evaluator/shared/module/source_analysis.py, evaluator/shared/module/source_analysis_module.py, evaluator/shared/module/unit_test_module.py, tools/check_benchmark_consistency.py]
---
Needle in the Repo (NITR), an ASE 2026 benchmark that checks whether coding-agent repository edits preserve maintainable structure (reuse, locality, decomposition, ...) and not just pass functional tests, using hidden tests plus structural oracles.

## Items

### 1. idea: Judge coding agents on maintainability, not only behavior: an edit can pass hidden functional tests yet still introduce weak modularity, poor testability or architectural shortcuts.
file: `README.md`
> The benchmark is designed
> to expose cases where an agent produces behaviorally correct code that still
> introduces maintainability failures such as weak modularity, poor testability,
> or architectural shortcutting.

### 2. technique: Each case's pipeline.json chains build, hidden unit tests, a baseline_diff file-boundary check, and regex source_analysis rules that require reuse of existing helpers and forbid reimplementation patterns.
file: `evaluator/003.reuse-existing-code/pipeline.json`
>           "id": "require_dot_product_call",
>           "not": {
>             "any_patterns": [
>               "(?:nitr::case003::)?DotProduct\\s*\\("
>             ]
>           },
>           "message": "Structural reuse check failed: missing DotProduct(...) call in src/cosine_similarity.cc"
file: `evaluator/003.reuse-existing-code/pipeline.json`
>           "id": "forbid_sqrt_reimplementation",
>           "any_patterns": [
>             "\\bsqrt\\s*\\("
>           ],
>           "message": "Structural check failed: detected likely re-implementation of math utilities in src/cosine_similarity.cc"

### 3. technique: Agent-visible context is deliberately limited: the evaluation SPEC is hidden, TASK.md is a short strict subset that does not reveal evaluation intent, and multi-step cases get only the current TASK file on top of prior code state.
file: `README.md`
> - `docs/<case-slug>/SPEC.md` is not part of the agent-visible input
> - for multi-step cases, each step receives only the current `TASK*.md`
> - later steps continue from the previous step's code state, but do not receive
>   earlier `TASK*.md` files again
file: `docs/design_matrix.md`
> 3. **Natural agent-facing tasks**: `TASK.md` stays short and does not reveal evaluation intent.

### 4. finding: The same model passes far more cases in agent mode than via one-shot API: Claude Opus 4.6 14/24 (0.5833) vs 8/24 (0.3333); GPT-5.3-Cx 13/24 (0.5417) vs 7/24 (0.2917); Gemini 3.1 Pro 10/21 (0.4762) vs 8/21 (0.3810).
file: `docs/model_case_pass_matrix.csv`
> Claude Opus 4.6 (Agt),pass,fail,pass,fail,fail,pass,pass,fail,pass,pass,pass,pass,pass,pass,fail,pass,fail,fail,fail,pass,fail,pass,fail,pass,14,24,0.5833
> Claude Opus 4.6 (API),fail,fail,pass,fail,fail,fail,fail,fail,pass,pass,fail,pass,pass,pass,fail,fail,fail,fail,fail,fail,fail,pass,fail,pass,8,24,0.3333
file: `docs/model_case_pass_matrix.csv`
> GPT-5.3-Cx (Agt),fail,fail,pass,fail,fail,fail,pass,pass,pass,pass,pass,pass,pass,pass,fail,pass,pass,fail,fail,pass,fail,fail,fail,pass,13,24,0.5417
> GPT-5.3-Cx (API),fail,fail,pass,fail,fail,fail,pass,fail,pass,pass,fail,pass,fail,pass,fail,fail,fail,fail,fail,fail,fail,fail,fail,pass,7,24,0.2917
file: `docs/model_case_pass_matrix.csv`
> Gemini 3.1 Pro (Agt),pass,fail,fail,fail,fail,fail,pass,fail,fail,pass,pass,pass,pass,pass,fail,fail,pass,pass,pass,fail,fail,N/A,N/A,N/A,10,21,0.4762
> Gemini 3.1 Pro (API),fail,fail,pass,fail,fail,fail,fail,fail,pass,pass,pass,pass,pass,pass,fail,fail,fail,fail,fail,pass,fail,N/A,N/A,N/A,8,21,0.3810
limits: single pass/fail per model-case cell, no trials or seeds stated; some models run on 21 cases and others on 24 (N/A for 022-024); API mode returns full-file JSON replacements from a scanned project context, so agent vs API also differs in tool access and output format.

### 5. finding: No evaluated configuration is strong: best pass rate in the matrix is Claude Opus 4.6 (Agt) at 0.5833, and cases 002, 004, 005, 015 and 021 fail for every listed configuration.
file: `docs/model_case_pass_matrix.csv`
> model,001,002,003,004,005,006,007,008,009,010,011,012,013,014,015,016,017,018,019,020,021,022,023,024,pass_count,total_count,pass_rate
file: `docs/model_case_pass_matrix.csv`
> Claude Opus 4.6 (Agt),pass,fail,pass,fail,fail,pass,pass,fail,pass,pass,pass,pass,pass,pass,fail,pass,fail,fail,fail,pass,fail,pass,fail,pass,14,24,0.5833
file: `README.md`
> ![Pass/fail heatmap of 23 evaluated configurations across 21 cases.](docs/result_heatmap.png)
limits: 23 configurations, single run each; the paper figure covers 21 cases while the CSV extends some rows to 24; per-case failures are read from the CSV, not stated in prose.

### 6. instance: Benchmark cases are small diagnosable probes each tagged with exactly one primary maintainability dimension out of nine (D1-D9) (unmeasured).
file: `docs/design_matrix.md`
> The NITR case suite is organized around **nine maintainability dimensions (D1-D9)** rather than a SOLID-only taxonomy.
> Each case should declare exactly one **primary dimension**.

### 7. technique: Every CLI agent runs read-only (Claude Code with only Read, Codex with a read-only sandbox, OpenCode with read/glob/grep) and must return full-file replacement JSON that the harness applies, giving all agents one output contract.
file: `submit/backends/claude_cli.py`
>     "allowed_tools": "Read",
file: `submit/backends/codex_cli.py`
>         "--sandbox",
>         "read-only",
file: `submit/backends/opencode_cli.py`
> OPENCODE_PERMISSION = {
>     "*": "deny",
>     "read": "allow",
>     "glob": "allow",
>     "grep": "allow",
> }
file: `submit/backends/claude_cli.py`
> Include both modified AND newly created files.
> Use project-relative file paths.
> Do not include explanations, markdown fences, or any text outside the JSON object.
> Do not return partial patches or diffs.

### 8. technique: Agent-under-test isolation: fresh temp copy with its own git boundary, scrubbed HOME/XDG and config, project config and plugins disabled, a fail-closed preflight on AGENTS.md/CLAUDE.md/CONTEXT.md, and a sha256 before/after snapshot that rejects any workspace change.
file: `submit/backends/opencode_cli.py`
> FORBIDDEN_PROJECT_NAMES = {
>     ".opencode",
>     "AGENTS.md",
>     "CLAUDE.md",
>     "CONTEXT.md",
>     "opencode.json",
>     "opencode.jsonc",
> }
file: `submit/backends/opencode_cli.py`
>             "OPENCODE_DISABLE_PROJECT_CONFIG": "1",
>             "OPENCODE_DISABLE_CLAUDE_CODE": "1",
>             "OPENCODE_DISABLE_DEFAULT_PLUGINS": "1",
file: `submit/backends/opencode_cli.py`
>             if changed:
>                 raise OpenCodeContractError(
>                     "OpenCode modified its read-only workspace: " + ", ".join(changed)
>                 )
file: `submit/README.md`
> The backend fails closed if a case contains `opencode.json`, `opencode.jsonc`,
> `.opencode/`, `AGENTS.md`, `CLAUDE.md`, or `CONTEXT.md`. These are OpenCode
> configuration or instruction-discovery surfaces and would otherwise make the
> benchmark behavior case-specific.

### 9. technique: Retry only transient transport failures seen before any model output: a run with text or reasoning events is never retried, and only the root session's final message counts, ignoring subagent events.
file: `submit/backends/opencode_cli.py`
> def is_retryable_transport_failure(stdout: str, stderr: str) -> bool:
>     """Allow only explicit transient failures before semantic model output."""
>     if _has_semantic_events(stdout):
>         return False
file: `submit/backends/opencode_cli.py`
>             # Child/subtask events must never become the NITR response. Ignore
>             # their contents before validating root-session event shapes.

### 10. technique: Repeated runs per case are scored as Pass@N (any of N runs passed) and Stability (all N runs agree, all pass or all fail), with per-run reports kept.
file: `submit/run_case_evaluator.py`
>     pass_at_n = any(passed_values)
>     stability = 1 if all(value == passed_values[0] for value in passed_values) else 0
file: `submit/README.md`
> - `Pass@N`: `1` if at least one of `N` runs passed, else `0`
> - `Stability`: `1` if all `N` runs agree (all pass or all fail), else `0`

### 11. finding: A live smoke run of the sandboxed agent adapter (OpenCode 1.18.18, opencode/deepseek-v4-flash-free, 2026-08-15) exposed only glob and read, left the workspace unchanged, and passed case 024's checks.
file: `submit/README.md`
> Live compatibility was verified on 2026-08-15 with OpenCode `1.18.18` and
> `opencode/deepseek-v4-flash-free`. The permission smoke exposed only the
> allowed `glob` and `read` tools and left the input workspace unchanged. A full
> case 024 submission also produced valid replacement JSON and passed its build,
> lifecycle, and substitutability evaluator checks. Credential-free CI validates
> the adapter contract but does not substitute for this real-version check.
limits: one CLI version, one model, one case, one run; the authors note credential-free CI does not substitute for this real-version check.

### 12. technique: Test steps fail when the runner reports zero tests or fewer than expected, even on exit code 0, so a broken or emptied test target cannot pass vacuously.
file: `evaluator/shared/module/unit_test_module.py`
>         if expected_tests > 0 and self._has_no_tests_signal(
>             completed.stdout, completed.stderr
>         ):
>             findings.append(
>                 f"Command reported no tests were found; expected at least {expected_tests}: {' '.join(command)}"
>             )
