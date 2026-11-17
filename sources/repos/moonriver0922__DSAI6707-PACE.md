---
repo: moonriver0922__DSAI6707-PACE
url: https://github.com/moonriver0922/DSAI6707-PACE
commit: 47741f46198dc2b6cdaa97fa5be83835bed0f1e7
studied: 2026-11-16
files_read: [README.md, outputs/pace/gate2_cap_align_15seed/PACE_GATE2_15SEED.md, outputs/pace/gate1/PACE_GO_NOGO.md, outputs/gate1/GO_NOGO.md, outputs/gate2/audit/GATE2_FAIRNESS_AUDIT.md, outputs/pace/gate2_cap_align_15seed/analysis/FALSE_RETENTION_GO_NOGO.md, src/pace/evidence.py, src/pace/survivor.py, src/policies/racing.py, src/policies/common.py, configs/pace_gate2_cap_align_15seed.yaml, tests/test_no_oracle_leak.py]
---
A course research project on evolutionary prompt optimization (AG News, Qwen2.5-7B-Instruct): how to allocate a fixed evaluation budget across candidate prompts and when a prompt may be discarded, with pre-registered go/no-go gates and stored run records.

## Items

### 1. technique: Discard a candidate prompt only when a no-costlier rival beats it on a paired bootstrap CI over shared eval samples (lower bound > epsilon, at least n_min_common shared samples); keep unresolved ones in a bounded archive of mu+K
file: `src/pace/evidence.py`
>     q is eliminated by p if cost_pop(p)<=cost_pop(q) and L_pq > epsilon,
>     with |S_pq| >= n_min_common. Uses only observed state.
file: `src/pace/survivor.py`
>     cap = mu + archive_k
file: `configs/pace_gate2_cap_align_15seed.yaml`
> epsilon: 0.0
> n_min_common: 8
> n_bootstrap: 200
> mu: 8
> archive_k: 8

### 2. finding: In offline replay at budget 640, point-estimate truncation wrongly eliminated 18.3% of reference-Pareto prompts; the paired-CI gate plus archive cut that to 2.5% without worse retained-set regret
file: `outputs/pace/gate1/PACE_GO_NOGO.md`
> | B0 point NSGA (μ=8) | 0.183 | 0.817 | 0.0007 | 8.0 |
> | PACE (μ=8, K=8) | **0.025** | **0.975** | **0.000** | 11.7 |
file: `README.md`
> Offline replay reduced false elimination from 18.3% to 2.5% at budget 640.
> That comparison uses different retention capacities (8 for B0, 16 for PACE),
> so it measures the combined gate-and-archive effect. The bootstrap gate is a
> selection heuristic; it has no simultaneous or anytime-valid coverage guarantee.
limits: 20 replay seeds on one frozen AG News x Qwen2.5-7B matrix; capacity confound (B0 keeps 8, PACE up to 16); authors note replay seeds are not independent datasets.

### 3. finding: Online with matched capacity, budget and evaluation, the gate gave +1.70 points held-out accuracy (80.1% vs 78.4%) over 15 paired seeds, not significant: 95% CI [−0.65, 4.05], p 0.150; the first 3 exploratory seeds alone showed +0.0483
file: `README.md`
> The mean paired accuracy difference is **+1.70 percentage points**, with a
> 95% Student-t interval of **[−0.65, 4.05] points** and a two-sided sign-flip
> permutation p-value of **0.150**. The interval includes zero. The first three
> seeds were exploratory; the remaining twelve extend that study. All runs use
> the same 200 held-out examples.
file: `README.md`
> | Held-out accuracy | 78.4% | 80.1% |
file: `outputs/pace/gate2_cap_align_15seed/PACE_GATE2_15SEED.md`
> - n = 15 fixed seeds
> - mean Δacc = **+0.0170**
> - 95% CI (Student-t) = **[-0.0065, +0.0405]**
> - Win / Tie / Loss = **8 / 4 / 3**
> - Paired sign-flip permutation p (two-sided, 100,000 perms) = **0.1496**
> - Exploratory 3-seed mean Δacc (retained) = +0.0483
limits: n = 15 seeds, one dataset (AG News), one model (Qwen2.5-7B-Instruct), shared 200-example test set; budget counter counts cache hits as observations; parent IDs incomplete in logs.

### 4. finding: A decision-impact-weighted eval allocator (DICE) did not beat plain Paired Racing: mean selection regret 0.0141 vs 0.0058 at budget 640, so the project stopped it rather than tune hyperparameters
file: `outputs/gate1/GO_NOGO.md`
> ## Primary comparison (budget 640)
>
> | policy     | mean regret | SD     |
> |------------|-------------|--------|
> | racing     | **0.0058**  | 0.0054 |
> | uniform    | 0.0059      | 0.0031 |
> | risk_only  | 0.0138      | 0.0194 |
> | **dice**   | **0.0141**  | 0.0155 |
file: `outputs/gate1/GO_NOGO.md`
> Do not scan hyper-parameters to force a win.
limits: 20 replay seeds on one 16-prompt AG News x Qwen2.5-7B matrix; uniform allocation was about equal to racing at 640/1280.

### 5. finding: Prompts selected by NSGA-II under concentrated evaluation scored 1.000 search accuracy but 0.775 to 0.820 on test (gaps 0.180 to 0.225), read as overfitting of noisy search estimates
file: `outputs/gate2/audit/GATE2_FAIRNESS_AUDIT.md`
> - nsga2_racing s123: search=1.000, test=0.820, gap=0.180
> - nsga2_racing s42: search=1.000, test=0.780, gap=0.220
> - nsga2_racing s456: search=1.000, test=0.775, gap=0.225
file: `outputs/gate2/audit/GATE2_FAIRNESS_AUDIT.md`
> - Large search_acc−test_acc gaps on some NSGA winners (e.g. search_acc=1.0) suggest noisy/overfit search estimates under concentrated eval — aligns with exploitation-under-noise hypothesis.
limits: 3 seeds per arm; the same audit flags the NSGA vs random-search comparison as unfair (40 vs 24 new candidates, different operators).

### 6. instance: Experiments run through pre-registered gates with a precommitted go/no-go rule, frozen configs, and explicit non-claims; negative results are kept, not relabeled (unmeasured)
file: `outputs/pace/gate1/PACE_GO_NOGO.md`
> Precommitted rule: H0_rate≥0.05 ∧ Δ false-elim &lt; 0 ∧ Δ regret ≤ 0.002 → **GO**.
file: `configs/pace_gate2_cap_align_15seed.yaml`
> # Do not retune hyperparameters from interim results.

### 7. technique: Leak test for eval-allocation policies: flip unobserved oracle cells and assert the chosen queries are unchanged; as written, the first test compares two identical states and never passes the flipped oracle to the policy
file: `tests/test_no_oracle_leak.py`
> """Policies must not change when hidden (unobserved) oracle cells are flipped."""
file: `tests/test_no_oracle_leak.py`
>         # Flip hidden cells in a twin oracle; states are identical observations.
>         _ = _clone_oracle_flip_hidden(synthetic_oracle, state_a)
