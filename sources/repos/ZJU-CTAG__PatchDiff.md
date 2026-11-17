---
repo: ZJU-CTAG__PatchDiff
url: https://github.com/ZJU-CTAG/PatchDiff
commit: 0a8ed608f9f19396e1bb3f6f3dd88b0fb88b49d6
studied: 2026-11-16
files_read: [readme.md, src/llm.py, src/framework.py, src/extractor.py]
---
Replication package for a study of whether SWE-bench "solved" issues are solved correctly: PatchDiff uses an LLM to generate differential tests that pass under the developer (oracle) patch and fail under an agent's plausible patch, or vice versa. The study's numbers are hosted on Zenodo, not in the repo.

## Items

### 1. instance: Passing the benchmark's tests is not proof an agent patch is correct; checking agent patches against a reference with generated differential tests is a second verification layer (unmeasured here).
file: `readme.md`
> This is the replication package for our paper `Are "Solved Issues" in SWE-bench Really Solved Correctly? An Empirical Study`, 

### 2. technique: A generated test counts as differential when it passes on one patch and fails on the other, computed from the pass/fail sets of two containers running the same test file.
file: `src/framework.py`
> differential_tests = list((oracle_passed & model_failed) | (oracle_failed & model_passed))
file: `src/llm.py`
> If you identify any differences, create a new test file that passes with one patch but fails with the other. \

### 3. technique: Prompt context is built from execution traces: run developer tests, pick up to 10 public APIs that reach modified functions with the shortest traces, include both patches' call traces, slim files to relevant functions, keep 3 example tests.
file: `src/framework.py`
> def run(self, timeout, max_repair: int = 2, n: int = 1, no_relevant: bool = False, max_api: int = 10, runall: bool = True):
file: `src/framework.py`
> public_apis_len.sort(key=lambda x: x[1])
>         return [i[0] for i in public_apis_len][:limit]
file: `src/extractor.py`
> def limit_test_files(slimmed_test_files: dict[str, str], trace_model: str|None, trace_oracle: str|None, limit: int = 3):
file: `src/llm.py`
> The call trace calling {public_apis[0][1]}{" in the example test file" if example_test else ""} after applying patch 1: 

### 4. technique: The agent patch is sliced to only the files the tests actually trigger before going into the prompt, dropping edits to irrelevant files.
file: `src/extractor.py`
> if patch_file.path in triggered_modified_files:
>             triggered_files.add(patch_file.path)
>             filtered_patch.append(str(patch_file))

### 5. technique: Sample n=10 candidate tests per request; when a test fails on the oracle patch, feed the error back for an LLM repair, up to 2 repairs, told to adjust failing assertions so the test passes on the reference.
file: `readme.md`
> * `-n`: number of choices for LLMs to generate for each request, default to 10. e.g., `-n 5`
> * `-r`: number of attempts to repair a generated test, default to 2. e.g., `-r 1`
file: `src/framework.py`
> if not oracle_failed or repair_try > max_repair:
>                             break
file: `src/llm.py`
> If the test failed due to assertions, adjust the failed assertions to make the test pass.

### 6. technique: Differential tests are re-run 20 times on each patch; a test is kept only if its pass/fail outcome is stable across runs, filtering flaky generated tests.
file: `src/framework.py`
> flaky_iterations=20
file: `src/framework.py`
> if i == 1:
>                         oracle_always_passed = oracle_passed_set
>                     else:
>                         oracle_always_passed &= oracle_passed_set
>                     oracle_once_failed |= oracle_failed_set
