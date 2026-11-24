---
repo: PointFiveLabs__ai-efficiency-benchmark
lens: coverage
---
## Items

### finding: In one coding-agent cost benchmark, author-assigned labels tracked results for easy to hard (success 1.00, .955, .841), but very_hard was miscalibrated (.909): 2 of 4 very_hard tasks were long read-only chains
file: `deliverables/TASK_DIFFICULTY_ANALYSIS.md`
> Pre-assigned vs empirical (baseline arm): easy sr 1.00/2.9 turns/$0.036 →
> medium .955/4.3/$0.048 → hard .841/11.5/$0.119 — monotonic, labels valid.
> **very_hard miscalibrated**: sr .909, 8.7 turns, $0.072 (easier than hard).
> Cause: 2 of 4 very_hard tasks (long_click_audit, long_synth_incident) are
> read-only chains that models handle above expectation; dbg_multi_batch and
> log_prod_hard behave as intended. Action: labels kept frozen; flagged for the
> next suite revision (split "long" from "hard").
limits: Baseline arm only, all models pooled (Claude haiku/sonnet runs, 27 characterization tasks, 2 reps); very_hard has only 4 tasks; the cause is the authors' reading, not tested.
decision: evaluation/9 (supports): Shows a length-based label overrating difficulty: long but read-only tasks were easier, which supports not taking size or length alone as the difficulty gauge.
