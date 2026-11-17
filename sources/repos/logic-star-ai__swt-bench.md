---
repo: logic-star-ai__swt-bench
url: https://github.com/logic-star-ai/swt-bench
commit: eee38624e36a1b39976fffa2bddbc4c3c754d293
studied: 2026-11-16
files_read: [README.md, src/evaluation.md, docs/README.md, docs/runs.csv, src/grading.py, src/run_evaluation.py, src/exec_spec.py, src/log_parsers.py, src/main.py, src/dataset.py, dataset/swt_bench.py, dataset/swe_bench_contamination.py, dataset/determine_filter.py]
---
SWT-Bench is a benchmark and Docker evaluation harness (built on the SWE-bench harness) for code agents that write reproducing tests for real GitHub issues: a test must fail on the original code and pass once the fixing patch is applied.

## Items

### 1. technique: Grade a generated test by differential execution: run it before and after the gold fix and require new fail-to-pass tests beyond the baseline, with no new pass-to-fail or fail-to-fail tests.
file: `src/grading.py`
>     added_p2f = pred_f2p.issuperset(base_f2p) and len(pred_f2p.difference(base_f2p)) > 0
>     not_added_x2f = len(pred_p2f.difference(base_p2f)) == 0 and (len(pred_f2f.difference(base_f2f)) == 0)
> 
>     return added_p2f and not_added_x2f, len(pred_f2p.difference(base_f2p))
file: `README.md`
> By default, SWT-Bench operates in unit test mode, where model predictions are treated as unit tests to be integrated into the existing test suite. The evaluation harness runs the modified parts of the test suite and reports changes to compute the success rate. Successful patches add a pass-to-fail test without causing existing tests to fail.

### 2. technique: Each prediction runs in 6 configurations (predicted tests, gold tests, no added tests; each before and after the gold code patch) so the agent's effect is measured against both a gold reference and the existing suite.
file: `src/run_evaluation.py`
>         patch_ids = ["pred_pre__" + patch_id_base, "pred_post__" + patch_id_base, "gold_pre", "gold_post", "base_pre", "base_post"]
>         test_patches = [model_patch, model_patch, test_spec.golden_test_patch, test_spec.golden_test_patch, None, None]
>         code_patches = [None, test_spec.golden_code_patch, None, test_spec.golden_code_patch, None, test_spec.golden_code_patch]

### 3. technique: Secondary metric "coverage delta": the fraction of executable lines changed by the gold patch that the generated tests newly cover relative to the existing suite, measured with a trace tool restricted to the changed files.
file: `src/grading.py`
>         coverage_delta_pred_removed = get_coverage_delta(executable_removed_lines, coverage_base_removed, coverage_pred_removed)
>         coverage_delta_pred_added = get_coverage_delta(executable_added_lines, coverage_base_added, coverage_pred_added)
file: `src/grading.py`
>         report_map[instance_id]["coverage_delta_pred"] = n_coverage_delta_pred / n_executable_lines
file: `src/exec_spec.py`
>         trace_pattern = f"python3 {trace_path} --count -C coverage.cover --include-pattern '/testbed/{changed_files_pattern}'"

### 4. technique: A simpler reproduction-script mode scores a standalone script only by exit code (0 pass, nonzero fail), without running the test suite.
file: `src/log_parsers.py`
>     exit_code = re.findall(r"^\+ echo (\d+)$", log, re.MULTILINE)
>     if not exit_code:
>         return {}
>     name = "reproduction_script"
>     status = TestStatus.PASSED.value if exit_code[0] == "0" else TestStatus.FAILED.value

### 5. technique: Remove flaky or broken benchmark instances by keeping only those the gold solution resolves in every one of 5 repeated validation runs.
file: `dataset/determine_filter.py`
>     if dataset_name == "princeton-nlp/SWE-bench_Lite":
>         methods = [
>             ("gold", f"validate-gold-{i}")
>             for i in range(1, 6)
>         ]
file: `dataset/determine_filter.py`
>         resolved_instances &= {instance_id for instance_id, report in reports.items() if report["resolved"] and no_error_filter(report)}

### 6. technique: Contamination check: build a subset with equal numbers of instances created before and after a model training cutoff (default 2023-04-30), sampled with a fixed seed, to compare performance across the cutoff.
file: `dataset/swe_bench_contamination.py`
> Creates a subset of the SWE-bench with a balanced number of instances before and after a cutoff date.
file: `dataset/swe_bench_contamination.py`
>     cutoff: str = "2023-04-30",
>     seed: int = 0,

### 7. finding: Leaderboard (Lite): giving OpenHands (Claude Sonnet 3.5) a CI environment setup raises success from 22.8 to 28.3 and coverage increase from 43.6 to 52.4; reproduction-mode DevstralTestGen reaches 89.1.
file: `docs/runs.csv`
> lite,,DevstralTestGen,Devstral 2,89.1,57.6,2026-03-13,reproduction
file: `docs/runs.csv`
> lite,,OpenHands,"Cl. Sonnet 3.5, CI setup",28.3,52.4,2025-02-18,unittest
> lite,,OpenHands,"Cl. Sonnet 3.5, vanilla",22.8,43.6,2025-02-18,unittest
file: `docs/runs.csv`
> table_type,emojis,model_name,model_details,success_rate,coverage_increase,date,data_mode
limits: leaderboard rows, one run per entry, no trials or seeds stated; unittest and reproduction modes are different tasks and not directly comparable; Lite has 276 instances.

### 8. finding: Gold reference tests set the ceiling: P->P of 10.86 / 15.01 / 17.65 and coverage delta of 71.84 / 69.12 / 65.13 on Lite (276), Verified (433), Full (2294), so even perfect tests do not cover all changed lines.
file: `README.md`
> | # Instances                        | 276   | 433      | 2294  |
> | P->P (Gold)                        | 10.86 | 15.01    | 17.65 |
> | Coverage Delta (Δᵃˡˡ)  (Gold)      | 71.84 | 69.12    | 65.13 |
limits: gold reference runs only; README states Applicability, Success Rate, F->X and F->P are 100% each for gold.

### 9. instance: Evaluating an agent's output requires stripping its side effects: for OpenHands, top-level files (stale reproduction scripts) and edits to setup.py, pyproject.toml and requirements.txt are discarded before grading. (unmeasured)
file: `README.md`
> For our evaluation of OpenHands, we automatically discard all top-level files to remove stale reproduction scripts generated by the agent.
> Moreover, for the evaluation of the agent in the correct environment, we discard changes to `setup.py`, `pyproject.toml` and `requirements.txt` files, as they are changed by the test setup and conflict with the repeated evaluation.

### 10. instance: Zero-shot prompts ask for tests in a custom, function-level diff format (rewrite/insert with approximate line numbers, EOF/BOF) instead of unified diffs, and forbid fixing the issue itself. (unmeasured)
file: `dataset/swt_bench.py`
> Present the test cases as a diff (custom format, explained below).
file: `dataset/swt_bench.py`
> Insertion can only be done at the end or beginning of the file, indicated by EOF or BOF respectively.
file: `dataset/swt_bench.py`
> Make sure to implement only test cases and don't try to fix the issue itself.
