---
repo: SKYLENAGE-AI__SWE-CI
url: https://github.com/SKYLENAGE-AI/SWE-CI
commit: b2a0620f0168a5a89681be7919a98d9a49ab22af
studied: 2026-11-16
files_read: [README.md, config.toml, src/swe_ci/benchmark/prompt.jinja2, src/swe_ci/benchmark/run.py, src/swe_ci/benchmark/summarize.py, src/swe_ci/benchmark/utils/score.py]
---
A benchmark for coding agents maintaining a codebase over many iterations: from a base commit, an architect agent and a programmer agent loop through "run tests, write requirements, modify code" until a later reference commit's tests pass, scored by average normalized change in passing tests. The leaderboard is only an image, so no numeric result is quotable from text.

## Items

### 1. idea: Judge coding agents on whether correctness is sustained across a sequence of changes, not on one-shot fixes, since good maintenance also lowers the cost of staying correct later.
file: `README.md`
> The core insight behind SWE-CI is that **good maintenance not only ensures the functional correctness of the current code, but also minimizes the difficulty of keeping the code functionally correct in the future.**

### 2. technique: Two-role CI loop: an architect agent reads non-passed test reports and writes 1 to 5 prioritized requirements to an XML file; a programmer agent implements them; an external pytest run regenerates the gap, for up to 20 epochs or until the gap is 0.
file: `src/swe_ci/benchmark/prompt.jinja2`
> From all identified reasons, filter out the most critical code change requirements, limited to **1 to 5 items**. Follow the principle of small-step iterations and consider the programmer's workload; do not attempt to fix too many failed tests or propose too many requirements at once.
file: `config.toml`
> max_epoch = 20                               # Maximum number of iterations in code evolution.
file: `src/swe_ci/benchmark/run.py`
> if current_epoch >= CONFIG.evolve.max_epoch or gap == 0:

### 3. technique: Neither agent may run tests; verification is done only by the harness in a fresh container, and an epoch whose pytest run fails to produce a report is recorded with gap -1 rather than trusted.
file: `src/swe_ci/benchmark/prompt.jinja2`
> <no_execution>You are strictly PROHIBITED from actively executing pytest, unittest, or any other test commands or scripts. Verification work is completed by an external system; you do not need to consider it.</no_execution>
file: `src/swe_ci/benchmark/run.py`
> if returncode <= 1 and has_report:
>                     copy_file_from_container(container_name, report_path, tmp_dir)
>                     keep_this_epoch = True

### 4. technique: Requirement-driven mode physically removes the test folder from the programmer's container and restores it after, so the architect's document must be a self-contained spec and the programmer cannot overfit or edit tests.
file: `src/swe_ci/benchmark/run.py`
> if CONFIG.mode == "rdd":
>                         remove_item_from_container(container_name, "/app/code/tests")
file: `src/swe_ci/benchmark/prompt.jinja2`
> The programmer's workspace contains NO test files. You MUST NOT mention, reference, or imply the existence of any tests, test paths, nodeids, or test frameworks in the requirement document.

### 5. technique: Average Normalized Change scores every iteration: gains are normalized by the gap to the reference test count, regressions by the initial pass count, and runs that end early are padded with their last value.
file: `src/swe_ci/benchmark/summarize.py`
> if p > init_pass:
>             change = (p - init_pass) / total_gap if total_gap > 0 else 1.0
>         elif p < init_pass:
>             change = (p - init_pass) / init_pass if init_pass > 0 else -1.0
file: `src/swe_ci/benchmark/summarize.py`
> fill_value = evo_seq[-1] if actual_len > 0 else init_pass
