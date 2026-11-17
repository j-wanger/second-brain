---
repo: LiveCodeBench__LiveCodeBench
url: https://github.com/LiveCodeBench/LiveCodeBench
commit: 28fef95ea8c9f7a547c8329f2cd3d32b92c1fa24
studied: 2026-11-16
files_read: [README.md, ERRATA.md, lcb_runner/prompts/self_repair.py, lcb_runner/evaluation/compute_scores.py, lcb_runner/evaluation/pass_k_utils.py, lcb_runner/evaluation/testing_util.py, lcb_runner/benchmarks/code_generation.py, lcb_runner/lm_styles.py]
---
LiveCodeBench is a continuously refreshed code benchmark for LLMs (generation, self-repair, code execution, test output prediction) built from dated contest problems, with its own runner and execution-based grader.

## Items

### 1. technique: Contamination control by time window: each problem carries its contest date, and scores are recomputed only over problems released after a cutoff (for example, after a model's training date).
file: `lcb_runner/evaluation/compute_scores.py`
>     if args.start_date is not None:
>         args.start_date = datetime.strptime(args.start_date, "%Y-%m-%d")
>         results = [
>             result for result in results if args.start_date <= result["contest_date"]
>         ]
file: `README.md`
> Particularly, you can provide `--start_date` and `--end_date` flags (using the `YYYY-MM-DD` format) to get scores over the specified time window. In our paper, to counter contamination in the DeepSeek models, we only report results on problems released after August 2023. You can replicate those evaluations using:

### 2. technique: Self-repair loop feeds execution feedback back into the prompt: error type (compile, wrong answer, timeout, runtime), the failing input, generated output and expected output, each truncated to 300 chars keeping head and tail.
file: `lcb_runner/prompts/self_repair.py`
> elif metadata["error_code"] == -2:
>         # wrong answer
>         message = f"The above code is incorrect and got a wrong answer.\nInput: {metadata['inputs']}\nGenerated Output: {metadata['output']}\nExpected: {metadata['expected']}"
file: `lcb_runner/evaluation/testing_util.py`
> def truncatefn(s, length=300):
>     if isinstance(s, str):
>         pass
>     else:
>         s = str(s)
>     if len(s) <= length:
>         return s
> 
>     return s[: length // 2] + "...(truncated) ..." + s[-length // 2 :]

### 3. technique: pass@k is computed with the unbiased estimator 1 - C(n-c,k)/C(n,k) over n samples per problem, a sample counting as correct only if every test passes.
file: `lcb_runner/evaluation/pass_k_utils.py`
> def estimator(n: int, c: int, k: int) -> float:
>         """Calculates 1 - comb(n - c, k) / comb(n, k)."""
>         if n - c < k:
>             return 1.0
>         return 1.0 - np.prod(1.0 - k / np.arange(n - c + 1, n + 1))
file: `lcb_runner/evaluation/pass_k_utils.py`
> all_correct.append(np.all(gen > 0))

### 4. technique: Executing model code under a "reliability guard": memory rlimits plus nulling destructive os/shutil/subprocess functions, explicitly documented as not a security sandbox.
file: `lcb_runner/evaluation/testing_util.py`
>     This disables various destructive functions and prevents the generated code
>     from interfering with the test (e.g. fork bomb, killing other processes,
>     removing filesystem files, etc.)
>     WARNING
>     This function is NOT a security sandbox. Untrusted code, including, model-
>     generated code, should not be blindly executed outside of one.
file: `lcb_runner/evaluation/testing_util.py`
>     os.kill = None
>     os.system = None

### 5. finding: Execution time limits alone cause under 0.5 points of variation in pass@1 and pass@5; larger swings point to too much evaluation parallelism or too short timeouts.
file: `README.md`
> Note that time limits can cause slight (`< 0.5`) points of variation in the computation of the `pass@1` and `pass@5` metrics.
> If you observe a significant variation in performance, adjust the `--num_process_evaluate` flag to a lower value or increase the `--timeout` flag.
limits: none stated (no trial count, model or hardware given)

### 6. instance: Single-reference graders mark correct answers wrong when a problem accepts multiple outputs; the benchmark keeps an errata list of such problems plus interactive and broken-test problems instead of silently dropping them (unmeasured).
file: `ERRATA.md`
> Particularly, these problems accept multiple possible outputs, while the benchmark grades for only one specific output. Thus some correct solutions may be marked as incorrect and can add noise to the benchmark results.
file: `ERRATA.md`
> Note that these problems will not affect model comparison results since no model can solve these problems.

### 7. instance: Holistic evaluation across several code tasks, because model rankings change between tasks and HumanEval scores may reflect overfitting (unmeasured in the repo; the numbers are only in images).
file: `README.md`
> Next, we evaluate models on different code capabilities and find that relative performances of models do change over tasks (left). 
file: `README.md`
> The red group contains models that perform well on HumanEval but poorly on LiveCodeBench, while the green group contains models that perform well on both.

### 8. instance: Pruning test cases to make a cheaper "lite" eval that the authors claim gives similar estimates much faster (unmeasured).
file: `README.md`
> **NOTE: We have pruned a large number of test cases from the original benchmark and created `code_generation_lite` which is set as the default benchmark offering similar performance estimation much faster.
