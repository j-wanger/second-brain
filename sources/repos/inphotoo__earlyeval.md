---
repo: inphotoo__earlyeval
url: https://github.com/inphotoo/earlyeval
commit: 7fd1a8e5b755e1f7ab642bcae77473b53e2bf1d0
studied: 2026-11-16
files_read: [README.md, configs/policy_presets.yaml, earlyeval/policies/safe_stop.py, earlyeval/evaluation/leakage.py, earlyeval/experiments/robustness_15pct.py, earlyeval/vendor/prefix_predict_model_holdout_answer/VENDOR_STATUS.md, earlyeval/vendor/prefix_predict_model_holdout_answer/ABLATION_DESIGN.md, earlyeval/vendor/prefix_predict_model_holdout_answer/feature_engineer.py, earlyeval/vendor/prefix_predict_model_holdout_answer/probability_calibration.py]
---
Research code for cutting agent-evaluation cost by stopping each benchmark run as soon as its pass/fail outcome is predictable from the trajectory prefix, using two calibrated LightGBM heads (success, failure) trained on other agents' labeled runs.

## Items

### 1. idea: An agent's final outcome is often evident from intermediate behavior long before the run ends, so evaluation cost can be cut within each task, complementary to using fewer tasks.
file: `README.md`
> > **Key insight.** An agent's final outcome is often evident from its intermediate behavior long
> > before the run finishes. An agent that applies the correct one-line fix at step 23 has already
> > resolved the task; an agent retrying the same edit against an unchanging error message has already
> > announced its failure.

### 2. technique: Dual-head safe-stop rule: after a minimum step, stop when calibrated success or failure probability crosses its threshold for k consecutive prefixes; if both fire, the larger margin wins; default thresholds 0.95/0.95, k=1.
file: `earlyeval/policies/safe_stop.py`
>         if success_hit and failure_hit:
>             # When both heads fire, use the larger threshold margin to choose
>             # the decision direction.
file: `earlyeval/policies/safe_stop.py`
>         # The consecutive gate avoids stopping on a single probability spike.
>         streak = streak + 1 if decision == last_decision else 1
file: `configs/policy_presets.yaml`
>     success_thr: 0.95
>     failure_thr: 0.95
>     min_step: 0
>     consecutive: 1

### 3. technique: Training expands each trajectory into all prefixes labeled with the final outcome and weights each prefix 1/T so long runs do not dominate; features include stall signals like repeated identical actions and submitting without testing.
file: `earlyeval/experiments/robustness_15pct.py`
>         frame["sample_weight"] = (1.0 / denom).astype(np.float32)
file: `earlyeval/vendor/prefix_predict_model_holdout_answer/feature_engineer.py`
>     "repeated_same_action_consecutive", "repeated_same_search_consecutive",
>     "repeated_same_view_consecutive", "looping_read_seen",
>     "edit_failed_seen", "submit_without_test_seen", "premature_submit_seen",

### 4. finding: At threshold 0.95 on SWE-bench Verified, early stopping cut 26.0% of steps, 32.7% input tokens, 28.7% output tokens with 1.1 pp mean per-agent resolve-rate deviation; Toolathlon cut 44.1% input tokens at 0.90.
file: `README.md`
> | **SWE-bench Verified** | 0.95 | **−26.0%** | **−32.7%** | **−28.7%** | 1.1 pp |
> | **TerminalBench** <sub>(unseen model)</sub> | 0.90 | **−25.4%** | **−42.7%** | **−27.9%** | 2.1 pp |
> | **TerminalBench** <sub>(unseen scaffold)</sub> | 0.85 | **−17.7%** | **−29.2%** | **−17.4%** | 2.0 pp |
> | **Toolathlon** | 0.90 | **−23.0%** | **−44.1%** | **−29.4%** | 0.9 pp |
file: `README.md`
> Token savings consistently **exceed** step savings, because early stopping truncates the long,
> context-bloated tail of a trajectory where each step is most expensive.
limits: leave-one-agent-out; SWE-bench Verified 500 tasks/16 agents (one scaffold, mini-SWE-agent), TerminalBench 89 tasks/37 agents, Toolathlon 108 tasks/22 agents; fixed seed 42; README says early stopping adds a ~1–2 pp systematic deviation and is not for canonical headline scores or brand-new benchmarks with no prior runs; code-only release, data not committed.

### 5. finding: Leaderboard ranking survives early stopping: Spearman rho 0.991 on SWE-bench Verified (16 agents), 0.959 to 0.994 elsewhere, though exact rank kept only 59% to 81%.
file: `README.md`
> | SWE-bench Verified | 16 | **0.991** | 81% | −26.0% |
> | TerminalBench <sub>(unseen model)</sub> | 37 | **0.959** | 59% | −24.6% |
> | TerminalBench <sub>(unseen scaffold)</sub> | 37 | **0.994** | 70% | −12.7% |
> | Toolathlon | 22 | **0.994** | 70% | −23.0% |
limits: TerminalBench and Toolathlon rank with the failure head alone, SWE-bench with both heads; leave-one-agent-out; single seed.

### 6. finding: Threshold is a monotone cost/fidelity knob on SWE-bench Verified: 0.75 cuts 63.4% steps and 81.5% input tokens at 4.1 pp deviation; 0.97 cuts 16.6% steps at 0.6 pp.
file: `README.md`
> | 0.75 | 88.3% | 87.4% | −63.4% | −81.5% | −69.7% | 4.1 pp |
file: `README.md`
> | 0.97 | 93.5% | 98.3% | −16.6% | −22.0% | −18.0% | 0.6 pp |
limits: SWE-bench Verified only, 16 agents, single scaffold; leave-one-agent-out.

### 7. finding: Failure is more predictable than success without reference solutions: failure head 89–99% precision everywhere, success head 88–94% on SWE-bench Verified but weak on reference-free benchmarks; the heads rarely fire on the same run.
file: `README.md`
> The asymmetry shows up empirically: the success head is reliable on SWE-bench Verified (88–94%
> precision) but weak on reference-free benchmarks, while the failure head stays strong everywhere
> (89–99% precision). That is why the reference-free configurations rank with the failure head alone.
file: `README.md`
> failure-only parts (e.g. −10.6% + −15.4% = −26.0% at 0.95), which means the two heads almost never
> fire on the same trajectory: positive and negative evidence rarely coincide within one run.
limits: none stated beyond the leave-one-agent-out setup; success-head numbers on reference-free benchmarks not given.

### 8. finding: Behavioral features drive early stopping: removing them drops coverage from 34.8% to 23.4%; removing gold-reference features drops it only to 32.1%, so the method transfers to benchmarks without gold solutions.
file: `README.md`
> | **Full (all features)** | **34.8%** | **95.0%** | **−26.0%** | **1.1 pp** |
> | w/o Behavioral | 23.4% | 94.7% | −16.4% | 0.8 pp |
> | w/o Textual | 35.9% | 94.5% | −26.5% | 1.2 pp |
> | w/o Reference | 32.1% | 93.9% | −24.7% | 1.2 pp |
limits: SWE-bench Verified, threshold 0.95, one family removed at a time.

### 9. finding: A cheap tree model beat neural and LLM judges as the step-level outcome predictor: LightGBM 34.8% coverage at 95.0% accuracy vs fine-tuned Qwen LoRA judge 18.7% at 90.7%, which also needs a forward pass every step.
file: `README.md`
> | **LightGBM** (ours) | **34.8%** | **95.0%** | **−26.0%** | 1.1 pp |
> | Direct MLP | 26.9% | 87.9% | −20.0% | 3.3 pp |
> | Linear (dense LR) | 9.7% | 43.8% | −7.7% | 5.5 pp |
> | Linear (TF-IDF LR) | 2.4% | 79.5% | −2.0% | 0.3 pp |
> | Local LLM judge (Qwen LoRA) | 18.7% | 90.7% | −17.9% | 0.8 pp |
limits: SWE-bench Verified, identical protocol, all calibrated at threshold 0.95; authors note the TF-IDF model looks safe only because it intervenes on 2.4% of runs.

### 10. finding: In the early-stop predictor's ablation, removing any single feature group within a family moved coverage by at most 1.3 pp on SWE-bench Verified, so outcome signal in agent trajectories is redundantly encoded
file: `README.md`
> Removing any *single* group within a family moves coverage by at most 1.3 pp: the signal is
> redundantly encoded, so missing inputs scale down coverage rather than degrade decision quality.
file: `README.md`
> SWE-bench Verified, threshold 0.95, one family removed at a time:
limits: SWE-bench Verified only (16 agents, mini-SWE-agent scaffold), threshold 0.95, leave-one-agent-out; per-group numbers are not shown in the README, only the bound; code-only release, data not committed.
