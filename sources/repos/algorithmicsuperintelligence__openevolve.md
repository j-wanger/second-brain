---
repo: algorithmicsuperintelligence__openevolve
url: https://github.com/algorithmicsuperintelligence/openevolve
commit: 73448d715968b3578d8458b16295e827edd2b6bf
studied: 2026-11-16
files_read: [README.md, docs/how-it-works.md, docs/system-messages.md, docs/faq.md, docs/configuration.md, openevolve/prompt/sampler.py, openevolve/config.py, openevolve/evaluator.py, openevolve/database.py, openevolve/novelty_judge.py, openevolve/utils/code_utils.py, openevolve/process_parallel.py, openevolve/prompts/defaults/diff_user.txt, examples/llm_prompt_optimization/README.md, examples/llm_prompt_optimization/config.yaml, examples/k_module_problem/README.md, examples/mlx_metal_kernel_opt/EVOLUTION_ANALYSIS.md, examples/mlx_metal_kernel_opt/README.md]
---
An open-source AlphaEvolve-style evolutionary coding agent: an LLM proposes diffs to a program, an evaluator scores them, and a MAP-Elites / island population database chooses what goes into the next prompt.

## Items

### 1. technique: Evaluator output (stderr, warnings, LLM feedback) is fed back into the next generation's prompt as "artifacts", each truncated at 20KB and passed through a regex secret-redaction filter first.
file: `openevolve/config.py`
>    include_artifacts: bool = True
>    max_artifact_bytes: int = 20 * 1024  # 20KB in prompt
>    artifact_security_filter: bool = True
file: `openevolve/prompt/sampler.py`
>            content = self._safe_decode_artifact(value)
>            # Truncate if too long
>            if len(content) > self.config.max_artifact_bytes:
>                content = content[: self.config.max_artifact_bytes] + "\n... (truncated)"
file: `openevolve/prompt/sampler.py`
>        redaction_patterns = [
>            (r"[A-Za-z0-9]{32,}", "<REDACTED_TOKEN>"),  # Long alphanumeric tokens
>            (r"sk-[A-Za-z0-9]{48}", "<REDACTED_API_KEY>"),  # OpenAI-style API keys

### 2. technique: Cascade evaluation runs cheap test stages first and stops scoring a candidate as soon as it misses a stage threshold (defaults 0.5, 0.75, 0.9), so expensive stages only run on promising programs.
file: `openevolve/config.py`
>    cascade_evaluation: bool = True
>    cascade_thresholds: List[float] = field(default_factory=lambda: [0.5, 0.75, 0.9])
file: `openevolve/evaluator.py`
>            # Check threshold
>            if not self._passes_threshold(
>                stage1_eval_result.metrics, self.config.cascade_thresholds[0]
>            ):
>                return stage1_eval_result

### 3. technique: Two-step novelty rejection: a candidate's code embedding is compared by cosine similarity to its island; only if similarity reaches 0.99 is an LLM judge asked NOVEL/NOT_NOVEL, ignoring renames and formatting.
file: `openevolve/config.py`
>    similarity_threshold: float = 0.99
file: `openevolve/database.py`
>            similarity = self._cosine_similarity(embd, other.embedding)
> 
>            if similarity >= max(max_smlty, self.similarity_threshold):
>                max_smlty = similarity
>                max_smlty_pid = pid
> 
>         if max_smlty_pid is None:
>             # No similar programs found, consider it novel
>             return True
> 
>         return self._llm_judge_novelty(program, self.programs[max_smlty_pid])
file: `openevolve/novelty_judge.py`
> Ignore trivial differences like:
> - Variable name changes
> - Minor formatting or style changes

### 4. technique: Edit scope is enforced in code, not only in the prompt: edits outside EVOLVE-BLOCK markers are reverted, changed markers reject the child, and a child whose edits were all outside is rejected.
file: `openevolve/utils/code_utils.py`
> def enforce_evolve_blocks(original_code: str, new_code: str) -> str:
>     """
>     Keep everything outside the evolve blocks identical to the original code
file: `openevolve/process_parallel.py`
>             try:
>                 enforced_code = enforce_evolve_blocks(parent.code, child_code)
>             except ValueError as exc:
>                 return _reject(error=str(exc))
file: `openevolve/process_parallel.py`
>                 if child_code == parent.code:
>                     return _reject(error="All edits were outside the EVOLVE-BLOCK regions")

### 5. technique: For large codebases, prior and top programs can be shown to the model as compact change descriptions instead of full code, shrinking the in-context history.
file: `openevolve/config.py`
>     # Large-codebase mode: represent programs in prompts via compact changes descriptions
>     programs_as_changes_description: bool = False
file: `openevolve/prompt/sampler.py`
>             use_changes = self.config.programs_as_changes_description
>             program_code = (
>                 program.get("changes_description", "") if use_changes else program.get("code", "")
>             )

### 6. finding: On a 625-combination deceptive config task scored only as "how many modules correct", iterative refinement solved 1/3 trials, OpenEvolve 3/3 (avg 52.3 iterations), random search 16%; with attributable feedback, iterative refinement solved 3/3 in 3 iterations.
file: `examples/k_module_problem/README.md`
> | **Random Baseline** | 16% | 43.3 (when found) | No learning baseline |
> | **Iterative Refinement** | 33% (1/3) | 13 (when found) | Gets stuck at 75% local optimum |
> | **OpenEvolve** | **100% (3/3)** | 52.3 | Always finds solution |
file: `examples/k_module_problem/README.md`
> | **Iterative (no feedback)** | 33% | 13 (when found) |
> | **Iterative (rich feedback)** | **100%** | **3** |
file: `examples/k_module_problem/README.md`
> **Search space**: 5⁴ = 625 possible combinations
file: `examples/k_module_problem/README.md`
> Both OpenEvolve and the iterative agent use `google/gemini-2.5-flash-lite` via OpenRouter API for a fair comparison.
limits: 3 trials per LLM method, 100 trials for random; one toy task; model google/gemini-2.5-flash-lite for both methods; the OpenEvolve config was tuned for this problem (temperature 0.9, 5 islands, migration_interval 3). The README's conclusion that evolution is "orders of magnitude faster" is not supported by its own table (52.3 iterations vs random's 43.3 when found), and its own rich-feedback result shows attribution, not search method, as the main factor.

### 7. idea: Feedback to an optimizing agent must be attributable and directly actionable; an opaque aggregate score gives the model nothing to learn from, and fixing attribution can beat changing the search algorithm.
file: `examples/mlx_metal_kernel_opt/EVOLUTION_ANALYSIS.md`
> The key insight: **KernelBench's metrics are designed to be directly actionable**. The LLM can understand "this kernel is 15% slower than baseline" but cannot learn from "combined_score = 2.96".
file: `examples/k_module_problem/README.md`
> 1. **Feedback attribution is the key factor**, not the optimization method

### 8. finding: A 25-iteration run evolving Metal attention kernels ended with the best kernel 3.2% slower than the MLX baseline (from -11.5% at start), with 8 of 25 programs (32%) failing bf16 compilation; the top-level README still lists "2-3x speedups" for this example.
file: `examples/mlx_metal_kernel_opt/EVOLUTION_ANALYSIS.md`
> | Total Iterations | 25 |
> | Programs Evaluated | 25 |
> | Compilation Failures (bf16) | 8 (32%) |
file: `examples/mlx_metal_kernel_opt/EVOLUTION_ANALYSIS.md`
> The evolution only improved from an initial -11.5% regression to -3.2% regression. It never exceeded baseline performance.
file: `README.md`
> | GPU optimization | Hardware-optimized kernel discovery, with 2-3x speedups on real hardware | [MLX Metal Kernels](examples/mlx_metal_kernel_opt/) |
limits: single run of 25 iterations; the `maximum_context_stress_test` benchmark was disabled; run after "validity fixes" to the evaluator; ~10 minutes per iteration. The authors attribute failure to the abstract combined_score, missing profiling data and a small prompt (1 parent, 3 top, 2 diverse programs).

### 9. finding: Evolving task prompts raised HotpotQA from 77.93% to 88.62% and IFEval from 95.01% to 97.41%, but HoVer fell from 43.83% to 42.90%; overall 67.29% to 73.71% over 11,946 samples.
file: `examples/llm_prompt_optimization/README.md`
> | **IFEval** | 95.01% | 97.41% | **+2.40%** ✅ | 541 |
> | **HoVer** | 43.83% | 42.90% | -0.93% | 4,000 |
> | **HotpotQA** | 77.93% | 88.62% | **+10.69%** ✅ | 7,405 |
> | **Overall** | 67.29% | 73.71% | **+6.42%** ✅ | 11,946 |
file: `examples/llm_prompt_optimization/README.md`
> - **Stage 1**: Quick test on 10 samples (must achieve 90% to proceed)
> - **Stage 2**: Comprehensive test on 40 samples
> - **Combined Score**: 70% task accuracy + 30% LLM feedback
file: `docs/system-messages.md`
> See the [LLM Prompt Optimization example](../examples/llm_prompt_optimization/) for a complete implementation, including the HotpotQA case study with +23% accuracy improvement.
limits: single run per dataset, no seeds or variance reported; evolution fitness used only 10 + 40 samples per candidate with 30% weight on LLM feedback; the evolving model in config.yaml is gemini-2.5-flash-lite and the evaluated task model is not stated next to the table. docs/system-messages.md cites "+23%" for HotpotQA, which contradicts the README's +10.69%.

### 10. finding: Evolving answers to 10 gsm8k examples for 1, 3, 10 and 15 iterations scored 80%, 90%, 80% and 70% exact match; more evolution iterations did not keep improving the score
file: `examples/lm_eval/README.md`
> $ python3 examples/lm_eval/lm-eval.py --tasks gsm8k --limit 10 --iterations 1
> [..]
> Headline metrics:
>   gsm8k           exact_match,strict-match 80.000%
file: `examples/lm_eval/README.md`
> $ python3 examples/lm_eval/lm-eval.py --tasks gsm8k --limit 10 --iterations 3
> [..]
> Headline metrics:
>   gsm8k           exact_match,strict-match 90.000%
file: `examples/lm_eval/README.md`
> $ python3 examples/lm_eval/lm-eval.py --tasks gsm8k --limit 10 --iterations 10
> [..]
> Headline metrics:
>   gsm8k           exact_match,strict-match 80.000%
file: `examples/lm_eval/README.md`
> $ python3 examples/lm_eval/lm-eval.py --tasks gsm8k --limit 10 --iterations 15
> [..]
> Headline metrics:
>   gsm8k           exact_match,strict-match 70.000%
file: `examples/lm_eval/README.md`
> - Be aware that this is an early implementation. No extensive benchmarks have been executed so far. With a limit to 10 tasks and 10 iterations, the benchmark is meaningless as is.
limits: 10 examples, one run per setting, model not stated; the author suspects the prompting is not ideal and calls the benchmark "meaningless as is"; early implementation; a one-example change moves the score 10 points.
