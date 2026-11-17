---
repo: SWE-rebench__SWE-bench-fork
url: https://github.com/SWE-rebench/SWE-bench-fork
commit: e4907b7a90eafaa1f0a6428fd04fe31cdd8b4284
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, swebench/harness/tracto_eval/README.md, swebench/harness/grading.py, swebench/harness/test_spec/test_spec.py, swebench/harness/test_spec/utils.py, swebench/harness/utils.py]
---
A fork of the SWE-bench evaluation harness adapted to run SWE-rebench tasks (automatically mined, per-instance environment specs and pre-built Docker images), with an optional TractoAI backend for evaluating hundreds of patches in parallel.

## Items

### 1. finding: MiniMax M2.5 with mini-swe-agent 1.14.4 on 105 SWE-rebench instances scored resolved_rate 42.9, 39.0 and 44.8 over 3 runs (mean 42.2, sample SD 3.0)
file: `README.md`
> An internal example run used MiniMax M2.5 as the model with `mini-swe-agent` 1.14.4 as the scaffold, a 128k context window, and a 300 step limit. The evaluation covered 105 instances from the `2026_01` and `2026_02` splits.
file: `README.md`
> | 1 | 42.9 |
> | 2 | 39.0 |
> | 3 | 44.8 |
>
> Mean `resolved_rate`: 42.2; sample standard deviation: 3.0.
limits: internal example run; 3 runs; one model (MiniMax M2.5) and one scaffold; 128k context, 300 step limit; 105 instances from the 2026_01 and 2026_02 splits. The spread (39.0 to 44.8) shows a single run can move about 6 points.

### 2. technique: Each task instance can carry its own install_config (test command, log parser, docker specs), which overrides the hand-written per-repo/version spec table, so mined tasks from arbitrary repos can be graded
file: `swebench/harness/test_spec/test_spec.py`
> if "install_config" in instance:
>         install_config = instance["install_config"]
>         specs = install_config
>     else:
>         install_config = None
>         specs = MAP_REPO_VERSION_TO_SPECS[repo][version]
file: `swebench/harness/grading.py`
> if test_spec.install_config is not None:
>         log_parser = MAP_REPO_TO_PARSER[test_spec.install_config['log_parser']]
>         test_cmd = test_spec.install_config['test_cmd']

### 3. technique: A patch counts as resolved only if all FAIL_TO_PASS tests now pass and all PASS_TO_PASS tests still pass; partial fixes are labelled separately
file: `swebench/harness/grading.py`
> - If fail-to-pass (Resolution) = 1 and pass-to-pass (Maintenance) = 1 -> FULL
>         - If (fail-to-pass (Resolution) < 1 and > 0) and pass-to-pass (Maintenance) = 1 -> PARTIAL
>         - Otherwise -> NO
