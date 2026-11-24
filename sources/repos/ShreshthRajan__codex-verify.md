---
repo: ShreshthRajan__codex-verify
url: https://github.com/ShreshthRajan/codex-verify
commit: 605efcdc4ac821e27a0880166ac8312cf63c10c2
studied: 2026-11-16
files_read: [README.md, experiments/README.md, experiments/ablation_study.py, results/ablation/ablation_summary_20251024_104905.md, results/ablation/ablation_table_all_configs_20251024_104905.md, results/ablation/ablation_study_results_20251024_104905.json, results/claude_patches/claude_patch_summary_20251012_235129.md, src/orchestration/result_aggregator.py, src/agents/correctness_critic.py, paper/main.tex]
---
A verifier for LLM-generated Python code that runs four static analyzers (correctness, security, performance, style; called "agents", but the code runs them without an LLM) in parallel and aggregates their issues into a PASS/WARNING/FAIL verdict.

## Items

### 1. finding: Static multi-analyzer verifier on 99 curated samples: 68.7% accuracy, 76.1% TPR, 50.0% FPR, versus test-execution Meta Prompt Testing at 8.6% FPR on a different dataset
file: `README.md`
> | Accuracy | 68.7% ± 9.1% | +28.7pp over Codex (40%) |
> | TPR (bug detection) | 76.1% | Matches Meta Prompt (75%) |
> | FPR (false alarms) | 50.0% | Higher than Meta (8.6%), static vs dynamic tradeoff |
file: `paper/main.tex`
> \emph{Ground truth quality}: Claude-generated samples (70/99) validated via automated checks but not manually verified for bug subtlety.
limits: n=99 curated samples (70/99 Claude-generated, not manually verified; 20 spot-checked), CI ±9.1%; Python only; samples 50-1500 characters; baselines come from different datasets and methods, which the authors say limits direct comparison.

### 2. finding: The repo's ablation contradicts its "multi-agent advantage" headline: on 29 samples the correctness analyzer alone scores 75.9%, the full four-analyzer system 72.4%, and the best is a pair at 79.3%; the +39.7pp is an average over configurations by count
file: `results/ablation/ablation_table_all_configs_20251024_104905.md`
> | 1 | Pair-C+P | C+P | 79.3% | 83.3% | 40.0% | 60.0% |
file: `results/ablation/ablation_table_all_configs_20251024_104905.md`
> | 3 | Single-C | C | 75.9% | 79.2% | 40.0% | 60.0% |
file: `results/ablation/ablation_table_all_configs_20251024_104905.md`
> | 6 | Full-All4 | C+S+P+St | 72.4% | 75.0% | 40.0% | 60.0% |
file: `results/ablation/ablation_summary_20251024_104905.md`
> - 1 agent: 32.8% average accuracy
> - 2 agents: 47.7% average accuracy (+14.9pp)
> - 3 agents: 61.2% average accuracy (+28.4pp from single)
> - 4 agents: 72.4% average accuracy (+39.7pp from single)
file: `results/ablation/ablation_study_results_20251024_104905.json`
> "samples_per_config": 29,
limits: 29 samples per configuration (the script's docstring says 34); single deterministic run; per-count averages include configurations without the correctness analyzer, which score 17.2-24.1%; none of this is stated as a limit by the source.

### 3. technique: Verdict aggregation weights analyzer scores (security 0.45, correctness 0.35, performance 0.15, style 0.05) and adds a CRITICAL issue when listed issue-type pairs co-occur, e.g. sql_injection plus hardcoded_secret with multiplier 3.0
file: `src/orchestration/result_aggregator.py`
> 'security': 0.45,       # Security is paramount for production (increased)
> 'correctness': 0.35,    # Correctness blocks deployment (increased)
> 'performance': 0.15,    # Performance affects scale (decreased)
> 'style': 0.05          # Style minimal influence (decreased - should not block)
file: `src/orchestration/result_aggregator.py`
> ('sql_injection', 'hardcoded_secret'): 3.0, # DB + credentials
file: `src/orchestration/result_aggregator.py`
> for (type1, type2), multiplier in self.compound_multipliers.items():
> if type1 in issue_types and type2 in issue_types:
> compound_issues.append(VerificationIssue(
> type="compound_vulnerability",
> severity=Severity.CRITICAL,

### 4. finding: Run on 300 Claude Sonnet 4.5 SWE-bench patches, the static verifier passed only 2.0% (72.0% FAIL, 23.0% WARNING), with no ground truth to say whether those verdicts are right
file: `results/claude_patches/claude_patch_summary_20251012_235129.md`
> - **FAIL**: 216 samples (72.0%)
> - **WARNING**: 69 samples (23.0%)
> - **PASS**: 6 samples (2.0%)
file: `paper/main.tex`
> Validation on 300 Claude patches (Section~6.4) mitigates this threat through ecological validity on authentic LLM outputs, though lack of ground truth prevents quantitative validation.
file: `results/claude_patches/claude_patch_summary_20251012_235129.md`
> Generated and evaluated **300 patches** using Claude Sonnet 4.5 for real SWE-bench issues.
limits: no ground truth for the 300 patches; 9 samples (3.0%) errored; the authors treat it as an ecological check, not a quantitative validation.

### 5. finding: Run on the SWE-bench Lite reference patches of 300 issues (known merged fixes), the static multi-analyzer verifier returned FAIL on 297 (99.3%) and PASS on 2 (0.7%); 50-issue June runs gave 98.0% FAIL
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
