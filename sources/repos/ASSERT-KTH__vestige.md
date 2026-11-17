---
repo: ASSERT-KTH__vestige
url: https://github.com/ASSERT-KTH/vestige
commit: d03e8a7f1bc2e7dc372b193a1ea2d81da08741fe
studied: 2026-11-16
files_read: [README.md, AGENTS.md, power_analysis.py, src/vestige/analysis/variance.py, src/vestige/analysis/non_determinism.py, src/vestige/loaders/claude_code.py, src/vestige/conf/all_results_config.yaml]
---
Trajectory analysis tool accompanying "On Randomness in Agentic Evals": loads coding-agent trajectories (nano-agent, R2E-Gym, Claude Code) from repeated SWE-bench runs and computes run-to-run variance, pass@k / pass^k, and divergence across temperature-0 runs.

## Items

### 1. finding: Across repeated SWE-bench runs, the standard deviation of pass@1 ranged from 0.7% (minimum) through 1.5% (median) to 1.8% (maximum); the paper used n=10 runs per agent.
file: `power_analysis.py`
>     # Based on observed data from SNR analysis
>     std_scenarios = [
>         {"std": 0.007, "label": "Minimum observed variance (σ = 0.7%)"},
>         {"std": 0.015, "label": "Median observed variance (σ = 1.5%)"},
>         {"std": 0.018, "label": "Maximum observed variance (σ = 1.8%)"},
>     ]
file: `power_analysis.py`
>             label="This paper (n=10)",
limits: values are hard-coded from an SNR analysis not included in the repo; models, scaffolds and benchmark subset behind them not stated in this file (config lists 10 runs at temperature 0.6 for Qwen3-32B nano-agent).

### 2. technique: Number of runs needed to claim an agent improvement is computed from observed run variance via Cohen's d: n = 2((z_alpha/2 + z_beta)/d)^2, plotted for improvements of 0.01 to 0.10 at power 0.8.
file: `power_analysis.py`
>     pooled_std = np.sqrt((std1**2 + std2**2) / 2)
>     cohen_d = abs(mean1 - mean2) / pooled_std
>
>     # Approximate sample size for t-test
>     z_alpha = stats.norm.ppf(1 - alpha / 2)
>     z_beta = stats.norm.ppf(power)
>
>     n = 2 * ((z_alpha + z_beta) / cohen_d) ** 2
file: `power_analysis.py`
>     improvements = [0.01, 0.02, 0.05, 0.10]
>     p_values = np.logspace(-3.5, -0.3, 50)
>     power = 0.8

### 3. technique: Per-instance unbiased estimators over n runs: pass@k (at least one of k succeeds) and pass^k = C(c,k)/C(n,k) (all k succeed), averaged across instances to report capability and reliability separately.
file: `src/vestige/analysis/variance.py`
>     if n - c < k:
>         return 1.0
>     return 1.0 - np.prod(1.0 - k / np.arange(n - c + 1, n + 1))
file: `src/vestige/analysis/variance.py`
>     if c < k:
>         return 0.0
>     return comb(c, k) / comb(n, k)

### 4. technique: Temperature-0 non-determinism is located by pairwise diffing trajectories of the same instance across runs: outcome and patch differences, plus the first step where tool-call count or names diverge.
file: `src/vestige/analysis/non_determinism.py`
>         # Check outcome difference
>         outcome_different = run1_resolved != run2_resolved
>
>         # Check patch difference
>         patches_different = traj1.generated_patch != traj2.generated_patch
file: `src/vestige/analysis/non_determinism.py`
>             # Compare tool calls in this step
>             if len(step1.tool_calls) != len(step2.tool_calls):
>                 diff.first_difference_step = step_idx
