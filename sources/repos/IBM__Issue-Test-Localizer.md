---
repo: IBM__Issue-Test-Localizer
url: https://github.com/IBM/Issue-Test-Localizer
commit: bd67b3ffdc8fdd39523e41b608920eddf0261f22
studied: 2026-11-16
files_read: [README.md, src/prompts.py, src/test_minimization.py, src/patch_selection_multi.py, tools/swe_agent_config.yaml, tools/regression_tests/config.yaml, results_logs/patch_ranking_logs/evaluation_logs/verified_claude.json, results_logs/patch_ranking_logs/evaluation_logs/lite_claude.json]
---
Artifact for the FSE 2026 paper "Can Old Tests do New Tricks for Resolving SWE Issues?" (TestLoc): an LLM-plus-coverage pipeline that picks a small set of existing regression tests relevant to an issue, then hands them to coding agents as a tool and uses them to rank candidate patches.

## Items

### 1. technique: Give a coding agent a curated regression-test tool (run_tests/list_tests) scoped to the issue, and forbid running tests by other means so the agent cannot pick wrong commands.
file: `tools/regression_tests/config.yaml`
>       IMPORTANT: You MUST use this tool to run regression tests. Do NOT try to run tests manually
>       with pytest, django test, or any other command - this tool automatically uses the correct
>       test command for each project (Django uses runtests.py, sympy uses bin/test, etc.).
>
>       This tool runs ONLY the specific tests defined in the regression test suite for this instance.
file: `tools/swe_agent_config.yaml`
>       2. BEFORE making any changes, run `run_tests` (no arguments needed) to execute the pre-defined regression tests. This establishes a baseline and helps you understand the codebase. This step is MANDATORY.

### 2. technique: Submit-time review hook: on first submit the agent is shown its full diff and told to rerun regression tests and revert any edited test files before submitting again.
file: `tools/swe_agent_config.yaml`
>           Thank you for your work on this issue. Please carefully follow the steps below to help review your changes.
>
>           1. Run `run_tests` to verify all regression tests still pass.
>           2. If you have modified any TEST files, please revert them to the state they had before you started fixing the issue.

### 3. technique: Test selection by greedy set cover over per-test line coverage of LLM-localized suspicious functions; an LLM breaks ties only when more than 3 tests tie, retrying without function bodies on token-limit errors.
file: `src/test_minimization.py`
> def _handle_ties(candidates, file, func, function_body, logger, model_name):
>     """Handle tie-breaking: if <= 3 candidates, keep all; else use LLM."""
>     if len(candidates) <= 3:
>         return candidates
file: `src/test_minimization.py`
>         logger.error(f"Retrying without function body due to token limits")

### 4. technique: Patch selection from many agent candidates: rank by regression tests passed, then keep only patches passing a reproduction test that was verified to fail on the clean repo; fall back to most frequent whitespace-normalized patch.
file: `src/patch_selection_multi.py`
>     # sort highest passed first, tie-breaker lowest failed
>     results.sort(key=lambda r: (-r.passed, r.failed))
>     max_passed = max((r.passed for r in results), default=0)
>     top = [r for r in results if r.passed == max_passed] if results else []
file: `src/patch_selection_multi.py`
>             if not repro_data["repro_fails_on_clean"]:
>                 continue
file: `src/patch_selection_multi.py`
>         best_patch, cnt = best_patch_by_occurrence(
>             instance_id, list(set(candidate_patches))
>         )

### 5. finding: Patch ranking with selected tests (Claude) resolved 278 of 500 SWE-bench Verified instances (494 submitted) and 135 of 300 SWE-bench Lite instances (298 submitted).
file: `results_logs/patch_ranking_logs/evaluation_logs/verified_claude.json`
>     "total_instances": 500,
>     "submitted_instances": 494,
>     "completed_instances": 494,
>     "resolved_instances": 278,
file: `results_logs/patch_ranking_logs/evaluation_logs/lite_claude.json`
>     "total_instances": 300,
>     "submitted_instances": 298,
>     "completed_instances": 298,
>     "resolved_instances": 135,
limits: raw evaluation logs only; no baseline or ablation numbers in the repo, Claude model version not named in these files; README notes "due to LLM nondeterminism, running the pipeline multiple times may produce slightly different results".
