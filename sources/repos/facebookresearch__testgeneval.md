---
repo: facebookresearch__testgeneval
url: https://github.com/facebookresearch/testgeneval
commit: 67ea3ff37643b3078413d6e4fadaae00ce8d9e5d
studied: 2026-11-16
files_read: [README.md, creation/filter_unittests.py, inference/configs/instruct_prompt.py, swebench_docker/context_manager.py, swebench_docker/swebench_utils.py, generate_report.py]
---
TestGenEval is a benchmark for LLM unit-test generation built from SWE-bench repositories: 1,210 code/test file pairs from 11 Python repos, scored by execution in per-version Docker images. It shows how to judge generated tests by what they exercise and catch, not just whether they pass.

## Items

### 1. idea: Generated tests should be judged by execution metrics beyond pass rate: coverage gained over existing tests and mutation score, each also reported only over passing tests
file: `README.md`
> For both task we use execution based metrics, including pass@1, pass@5 along with code coverage improvement, and mutation score improvement compared to the gold (human written) tests.
file: `README.md`
> - mutation score (mutation score of generated tests)
> - mutation score@pass (mutation score of generated tests for passing examples)

### 2. technique: Mutation score is computed with cosmic-ray against the code file, mutant timeout max(10s, 1.5x the test runtime), score = 100 minus the estimated survival rate with its 95% confidence range logged
file: `swebench_docker/context_manager.py`
>                 timeout=max(10, 1.5 * test_time),
file: `swebench_docker/context_manager.py`
>                     "cr-rate mutation.sqlite  --estimate --confidence 95.0".split(),
file: `swebench_docker/context_manager.py`
>             confidence_range = high - val
>             mutation_score = 100 - val

### 3. technique: Datapoints are dropped when the gold tests fail to produce coverage in any completion setting, and each kept datapoint stores baseline coverage so generated tests are scored as improvement over it
file: `creation/filter_unittests.py`
>         for setting in ["first", "last_minus_one", "last"]:
>             try:
>                 if baseline_datum[setting]["coverage"][0] == -1:
>                     bad_data = True
file: `swebench_docker/swebench_utils.py`
>             baseline_cov_info = swe_bench_instances[instance_id]["baseline_covs"]

### 4. technique: One code file yields four prompts by varying the test context given: none (full file generation), the preamble (first test), the file minus its last test, and the full file (an extra test)
file: `inference/configs/instruct_prompt.py`
>             first_context = self.PROMPT_COMPLETION.format(
>                 code_src=code_src, test_src=new_data["preds_context"]["preamble"]
>             )
>             last_context = self.PROMPT_COMPLETION.format(
>                 code_src=code_src, test_src=new_data["preds_context"]["last_minus_one"]
>             )
>             extra_context = self.PROMPT_COMPLETION.format(
>                 code_src=code_src, test_src=new_data["preds_context"]["last"]
>             )

### 5. instance: Output without a code fence is scored as a compilation error instead of being salvaged, so format compliance is part of the score (unmeasured)
file: `inference/configs/instruct_prompt.py`
>         if "```" not in text:
>             return "compilation error"
