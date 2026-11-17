---
repo: evalplus__evalplus
url: https://github.com/evalplus/evalplus
commit: 26d6d00bb1fd0fa37f39c99d5290da67891d1c5e
studied: 2026-11-16
files_read: [README.md, docs/evalperf.md, docs/execution.md, tools/tsr/README.md, tools/_experimental/README.md, evalplus/gen/chatgpt_gen.py, evalplus/gen/type_mut.py, evalplus/provider/utility.py, evalplus/sanitize.py, evalplus/eval/__init__.py, evalplus/eval/utils.py, evalplus/evaluate.py, evalplus/evalperf.py, evalplus/perf/sas.py, evalplus/config.py, evalplus/codegen.py, tools/tsr/minimization.py, tools/tsr/mutation_init.py]
---
EvalPlus is a code-generation evaluation framework that strengthens HumanEval and MBPP with many more generated test inputs (HumanEval+, MBPP+) and adds EvalPerf for code efficiency. Its lessons are about how weak test oracles inflate scores and how to harden an execution-based eval.

## Items

### 1. idea: Benchmark test suites are too weak to judge generated code; adding many more tests exposes fragile solutions, and the score drop measures how fragile a model's code is
file: `README.md`
> - ✨ **HumanEval+**: 80x more tests than the original HumanEval!
> - ✨ **MBPP+**: 35x more tests than the original MBPP!
file: `README.md`
> - ✨ **Coding rigorousness**: Look at the score differences! esp. before & after using EvalPlus tests! Less drop means more rigorousness in code generation; while a bigger drop means the generated code tends to be fragile.

### 2. technique: Test inputs are grown by asking an LLM for complex/corner-case inputs from seed inputs plus ground truth, then type-aware mutation; every new input must pass the task's contract before joining the seed pool
file: `evalplus/gen/chatgpt_gen.py`
> self.prompt_messages = [
>             "Please generate complex inputs to test the function.",
>             "Please generate corner case inputs to test the function.",
>             "Please generate difficult inputs to test the function.",
>         ]
file: `evalplus/gen/chatgpt_gen.py`
> if hash(str(new_input)) not in self.seed_hash:
>                     if trusted_check_exec(self.contract, [new_input], self.entry_point):
>                         self.seed_pool.append(new_input)
file: `evalplus/gen/type_mut.py`
> class TypedMutGen(MutateGen):

### 3. technique: Per-test timeout is max(4s floor, 4x the ground-truth runtime), with a 4GB default memory cap; timeouts and OOM count as failures
file: `docs/execution.md`
> We set the timeout $T=\max(T_{base}, T_{gt}\times k)$ where:
file: `evalplus/eval/__init__.py`
> time_limits = [max(min_time_limit, gt_time_limit_factor * t) for t in ref_time]
file: `evalplus/config.py`
> DEFAULT_GT_TIME_LIMIT_FACTOR = 4.0
> DEFAULT_MIN_TIME_LIMIT = 4.0
file: `evalplus/eval/__init__.py`
> # allow only 4GB memory usage

### 4. instance: The in-process execution guard disables destructive calls and caps memory but states it is not a security sandbox; the README routes untrusted model code through Docker (unmeasured)
file: `evalplus/eval/utils.py`
>     This function is NOT a security sandbox. Untrusted code, including, model-
>     generated code, should not be blindly executed outside of one. See the
>     Codex paper for more information about OpenAI's code sandbox, and proceed
>     with caution.

### 5. technique: Model output is sanitized by taking the longest syntactically valid line span, then keeping only imports and definitions reachable from the entry point in a tree-sitter dependency graph
file: `evalplus/sanitize.py`
> for i in range(len(lines)):
>         for j in range(i + 1, len(lines)):
>             current_lines = "\n".join(lines[i : j + 1])
>             if syntax_check(current_lines):
file: `evalplus/sanitize.py`
>     if entrypoint:
>         name2deps = get_deps(definition_nodes)
>         reacheable = get_function_dependency(entrypoint, name2deps)

### 6. technique: For chat models the assistant turn is prefilled with a response prefix and an open ```python fence, cut at a magic splitter, so the model continues straight into code
file: `evalplus/provider/utility.py`
>     response = f"""\
> {response_prefix}
> ```python
> {_MAGIC_SPLITTER_}
> ```
> """
file: `evalplus/codegen.py`
> response_prefix = "Below is a Python script with a self-contained function that solves the problem and passes corresponding tests:"

### 7. technique: Test-suite reduction picks a minimal test subset by greedy set cover over what each test kills (coverage, mutants, wrong LLM samples); the reduced HumanEval+ Mini is claimed 23+% faster with near-equal effectiveness
file: `tools/tsr/minimization.py`
>     # Greedy algorithm for min set cover
>     min_cover = []
>     while len(U) > 0:
file: `docs/execution.md`
> > 🚀 **Try out `HumanEvalPlus-Mini`!** which selects a _minimal_ set of additional tests with the highest quality, achieving almost the same effectiveness of the full version. Just add a **`--mini`** flag, it can run 23+% faster! (even faster if you evaluate all tests without fail-stop with `--test-details`).

### 8. technique: Efficiency is scored by Differential Performance Score: a passing sample's CPU instruction count is matched against reference solutions of graded speed, only on tasks with at least 10 of 100 samples passing
file: `docs/evalperf.md`
> * **Step 1**: We sample 100 solutions (`n_samples`) from each LLM to evaluate
> * **Step 2**: For tasks with at least 10 passing samples (`min_correct`), we perform efficiency evaluation
file: `evalplus/evalperf.py`
>                 if avg_sample_profile <= avg_ref_profile:
>                     result["matching_cluster_idx"] = j
>                     score = ref_score
>                     norm_score = 100 * (j + 1) / n_reference
file: `docs/evalperf.md`
>     * Yet, commonly used avg. speedup is biased towards tasks with larger efficiency gaps.

### 9. finding: Removing broken tasks from MBPP+ (399 to 378 tasks) is expected to raise pass@1 by about 4pp, so benchmark defects move scores measurably
file: `README.md`
> - **[2024-04-17 pre `v0.3.0`]**: MBPP+ is upgraded to `v0.2.0` by removing some broken tasks (399 -> 378 tasks). ~4pp pass@1 improvement could be expected.
limits: stated as an expectation ("could be expected"), no model, sample count or measurement setup given
