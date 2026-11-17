---
repo: UKGovernmentBEIS__optstop
url: https://github.com/UKGovernmentBEIS/optstop
commit: 1fa679ea82081a26c790c9e59f7e1365f8e34c4a
studied: 2026-11-16
files_read: [README.md, paper/README.md, paper/paper_results/RESULTS_SUMMARY.md, paper/validation/consistency/CONSISTENCY_RESULTS.md, paper/validation/validation_notes.md, optstop/rule.py, optstop/early_stopping.py]
---
Python package (UK AISI) for Bayesian optimal stopping of LLM evaluations: it plugs into inspect_ai's EarlyStopping protocol and stops running samples/epochs for a grouping once posterior credible intervals are narrow enough, with validation of how much bias early stopping introduces.

## Items

### 1. idea: Evaluation runs can be stopped adaptively once the score estimate is statistically settled, saving API cost and time without changing the conclusion
file: `README.md`
> Optimal stopping helps you **stop evaluating intelligently** when you have enough data, potentially saving substantial API costs and evaluation time, whilst maintaining statistical validity and reliability.

### 2. technique: Eval-loop hook re-runs Bayesian inference per grouping every reanalysis_interval (default 10) completed samples and skips remaining trials for groupings that met the stopping criteria
file: `optstop/early_stopping.py`
>         3. complete_sample(): Update scores, run periodic stopping checks
>            - Calls _run_stopping_inference() every reanalysis_interval samples
>            - Each call runs BOTH sample-level AND group-level checks automatically
>            - Updates schedule_status for samples/groups that meet stopping criteria
file: `optstop/early_stopping.py`
>         if self._decision_counters[grouping_name] % self.reanalysis_interval != 0:
>             return
file: `README.md`
> | `reanalysis_interval` | 10 | Run inference every N completed samples |

### 3. technique: Shadow mode runs every trial but records where stopping would have fired, so savings and bias can be measured against the full run before stopping is enacted
file: `optstop/early_stopping.py`
>         # Shadow mode: run all trials without stopping
>         if self.shadow_mode:
>             return None
file: `README.md`
> 2. **Test with shadow mode**: Run once with `shadow_mode=True` to see potential savings

### 4. technique: Conservatism gate for low scores: when observed success rate is below a threshold, the prior is boosted and the CI width used for stopping is multiplied by c, so near-zero performance needs far more evidence
file: `optstop/rule.py`
>     if p_hat < low_perf_threshold:
>         effective_width = (hi - lo) * conservatism
>     else:
>         effective_width = hi - lo

### 5. finding: Across a nine-cell matrix (low/mid/high performance x binary/ordinal/continuous scoring, 200 items x 10 epochs), early stopping saved a mean 81.1% of trials (range 57.2%-97.3%) with mean |diff| 0.0062; 6/9 cells accept_null, 0/9 reject_null
file: `paper/paper_results/RESULTS_SUMMARY.md`
> - **Shadow mode**: Full evaluation (200 items x 10 epochs) with stopping points recorded but not enacted
file: `paper/paper_results/RESULTS_SUMMARY.md`
> - **Mean efficiency**: 81.1% (range: 57.2% - 97.3%)
> - **Mean |diff|**: 0.0062 (on [0,1] normalised scale)
> - **Analysis D decisions**: 6/9 accept_null, 3/9 undecided, 0/9 reject_null
file: `paper/paper_results/RESULTS_SUMMARY.md`
> | `CI_delta` | 0.0001 | 10x larger than package default (0.00001) |
limits: optstop 0.3.1; one benchmark/model combination per cell; CI_delta set 10x the package default; validation notes say specific numbers come from specific datasets and are not general, frequentist CI calibration is untested, and ranking preservation under early stopping is untested; high_ordinal effect driven by a modal-vs-mean estimand mismatch.
file: `paper/validation/validation_notes.md`
> 2. **Ranking preservation under early stopping.** The package's most important practical property — whether early-stopped estimates preserve relative rankings between models — is untested.

### 6. finding: Replaying each cell under 15 shuffled item orders, every ordering stopped (100%), mean efficiency 89.1%, mean |delta-theta| 0.011, CI coverage 103/135; ordinal coverage fails (0/15 low_ordinal) because the stopper estimates the mode, not the mean
file: `paper/validation/consistency/CONSISTENCY_RESULTS.md`
> | **Mean** | **100%** | **89.1 +/- 0.7** | | | | | **0.011** | **0.020** | **103/135** | **0.826** |
file: `paper/validation/consistency/CONSISTENCY_RESULTS.md`
> - **low_ordinal (0/15 coverage)**: mode is exactly 0.10 (category 1/10), CI ~[0.093, 0.107]. The mean (0.110) is systematically above the mode because the score distribution is right-skewed (90% of scores = 1, with a few at 2-3).
limits: 15 reps per cell, one real eval log per cell, 4 chains 1000/1000 draws; ordinal theta uses rounded scores; validation notes state 100% binary/continuous coverage is partly a delta_cap artefact, not calibration evidence.
file: `paper/validation/validation_notes.md`
> 1. **Frequentist CI calibration.** The validation uses one dataset per cell (with 15 shuffle orderings). The 100% coverage for binary/continuous is explained by the delta_cap stopping criterion ensuring CI width ≥ 0.049, which absorbs the ~0.01 bias.

### 7. finding: Without the low-score guard (c=1) at 1% true performance, stopping fired after 120 trials with theta 0.027; c=10 used 1920 trials and estimated 0.007, with no effect of c above the threshold
file: `paper/validation/validation_notes.md`
> **3. Low conservatism risks premature stopping.** At perf=1% with c=1, the system stops after only 120 trials with theta=0.027. Higher `c` values (5, 10, 50) produce theta estimates of 0.007-0.008, much closer to the true performance.
file: `paper/validation/validation_notes.md`
> **2. Below threshold, conservatism increases data usage.** At perf=1%, increasing `c` from 1 to 10 increases trials used from 120 to 1920 (94% to 4% efficiency).
limits: synthetic binary data, 200 items x 10 epochs, 16 conditions, single data seed (multi-seed replication later confirmed non-monotonic behaviour at high c); low_performance_threshold set to 0.1 rather than the package default; theta is a CI midpoint, not a posterior mean.
