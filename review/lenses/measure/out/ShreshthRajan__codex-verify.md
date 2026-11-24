---
repo: ShreshthRajan__codex-verify
lens: measure
docs_read: [results/swe_bench_summary_20250621_134414.md, results/swe_bench_summary_20250621_135847.md, results/swe_bench_summary_20250621_215444.md, results/swe_bench_summary_20250622_005301.md, results/swe_bench_summary_20251012_182345.md, experiments/swe_bench_real_evaluator.py]
---
## Items

### finding: Run on the SWE-bench Lite reference patches of 300 issues (known merged fixes), the static multi-analyzer verifier returned FAIL on 297 (99.3%) and PASS on 2 (0.7%); 50-issue June runs gave 98.0% FAIL
file: `results/swe_bench_summary_20251012_182345.md`
> **CODEX-VERIFY** was evaluated against **300 real GitHub issues** from the SWE-bench Lite dataset, representing actual production bugs from popular open-source repositories.
file: `results/swe_bench_summary_20251012_182345.md`
> - **FAIL**: 297 samples (99.3%)
> - **PASS**: 2 samples (0.7%)
file: `results/swe_bench_summary_20250621_134414.md`
> **CODEX-VERIFY** was evaluated against **50 real GitHub issues** from the SWE-bench Lite dataset, representing actual production bugs from popular open-source repositories.
file: `results/swe_bench_summary_20250621_134414.md`
> - **FAIL**: 49 samples (98.0%)
file: `experiments/swe_bench_real_evaluator.py`
>         # Extract code from the patch to analyze
>         code_to_analyze = self._extract_code_from_patch(sample.patch)
limits: the reports do not say the input is the gold patch; the evaluator code reads the dataset's `patch` field (the reference fix) and analyzes code extracted from it, so FAIL reads as a false-alarm rate only if those fixes are taken as correct; single run each; 1 of 300 samples failed to evaluate (99.7% success); the reports' own conclusion claims practical applicability without addressing this.
