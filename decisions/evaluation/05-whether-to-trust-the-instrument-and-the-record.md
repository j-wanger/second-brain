---
id: evaluation/5
theme: evaluation
question: Whether to trust the instrument and the record
status: proposed
ideas:
- check-the-scoring-instrument
- compare-within-one-judge
- preregister-runs-keep-failures
- record-harness-version
- separate-environment-faults
- task-hardness-by-spent-budget
---
**Default:** Register every run before it starts and keep every outcome, including skips, timeouts and infrastructure failures, then audit the wins for shortcuts [[preregister-runs-keep-failures]]. Check the grading, logging, replay and costing code with invariants: the graded fraction, a replay that reproduces recorded results, who wrote each record [[check-the-scoring-instrument]]. Record harness and model version with every result and compare within one version [[record-harness-version]]. Report environment faults apart from agent faults [[separate-environment-faults]]. Compare conditions under one fixed judge and re-score a headline gain under a second [[compare-within-one-judge]]; when the judge may have changed, rescore frozen anchors [[anchors-separate-judge-drift]], sampled often enough to out-run the main monitor [[sparse-anchors-blame-the-system]].
**Why:** This code fails silently yet prints a plausible number; one audit failed most agent benchmarks it checked on outcome validity [[agent-benchmarks-mostly-invalid]]. Dropping invalid runs reversed one study's advice [[dropping-invalid-runs-reversed-advice]], and one model scored differently in agent mode and one-shot [[agent-mode-beat-one-shot-api]].
**Changes when:** an anomaly may be real behaviour. A model billed no reasoning because it chose not to reason [[no-reasoning-text-was-a-choice]]; check before calling it an instrument fault.

## History
- 2026-11-23: extracted verbatim from themes/evaluation.md section 5; ideas placed by the principles dry run (review/principles/)
