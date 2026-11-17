---
repo: huangd1999__UnLeakedTestBench
url: https://github.com/huangd1999/UnLeakedTestBench
commit: d992b2d95ff0bececa90bfccd1ea683a3a2bea18
studied: 2026-11-16
files_read: [README.md, src/prompt/system.txt, src/prompt/system_exec.txt, src/prompt/template_base.txt, src/prompt/template_line.txt, src/prompt/template_branch.txt, src/prompt/template_path.txt, src/prompt/line_oneshot_gencond.txt, src/prompt/line_oneshot_gentest.txt, src/generate_cov_openai.py, Ray/leakage_free.py, Ray/main.py, Ray/cc.py]
---
A benchmark for LLM unit-test generation on real-world Python functions, built to remove test cases that may have leaked into training data and paired with a leaked variant to measure contamination.

## Items

### 1. finding: Contamination inflates test-generation scores: averaged over 12 LLMs, leaked set gives 47.07% Pass@1 and 40.07% BCov vs 41.32% and 30.22% on the decontaminated set; TestEval gives 91.79%.
file: `README.md`
> | Metric | UnLeakedTestBench | PreLeakedTestBench | TestEval |
> |--------|-------------------|-------------------|----------|
> | Pass@1 | 41.32% | 47.07% | 91.79% |
> | LCov@k | 45.10% | 55.13% | 92.18% |
> | BCov@k | 30.22% | 40.07% | 82.04% |
> | Mut@k | 40.21% | 50.80% | 49.69% |
file: `README.md`
> 3. **Data contamination inflates performance**, particularly for branch coverage
file: `README.md`
> ### Performance Comparison (Average across 12 LLMs)
limits: 12 open models up to 33B (CodeLlama, Seed-Coder, DeepSeekCoder, Gemma-3, Qwen2.5-Coder, Phi-4-mini); 3,909 vs 18,169 functions, all cyclomatic complexity >= 10; ground-truth tests not released.

### 2. finding: Test-generation ability on the benchmark correlates with code-generation ability (rho = 0.79, p = 0.002).
file: `README.md`
> 2. **Strong correlation with code generation ability** (ρ = 0.79, p = 0.002)
limits: none stated beyond the 12 evaluated LLMs.

### 3. idea: Keep a benchmark's ground-truth answers private so they cannot leak into future training sets; publish inputs and results only.
file: `README.md`
> **Important**: To preserve benchmark integrity and prevent test case leakage into future LLM training sets, we do **not** release the ground-truth tests. Instead, we provide:

### 4. technique: Iterative K-query generation: the conversation keeps all earlier outputs and each round appends a fixed user turn demanding a different test that covers different statements and branches.
file: `src/generate_cov_openai.py`
> template_append="Generate another test method for the function under test. Your answer must be different from previously-generated test cases, and should cover different statements and branches."
file: `src/generate_cov_openai.py`
> messages.append({"role": "assistant", "content": generated_test})
>             messages.append({"role": "user", "content": template_append})

### 5. technique: Generated tests are judged by execution, not by the model: coverage via pytest-cov with branch tracking and fault detection via Cosmic-Ray mutation testing, each under a timeout.
file: `Ray/main.py`
> result = subprocess.run(['pytest', abs_test_file_path, f'--cov={abs_source_code_path}', '--cov-branch'], cwd=temp_dir, capture_output=True, text=True, timeout=30)
file: `Ray/main.py`
> subprocess.run(['cosmic-ray', 'exec', f'cosmic-ray.toml', f'cosmic-ray.sqlite'], cwd=working_dir, check=True, timeout=360*num_test_cases)
