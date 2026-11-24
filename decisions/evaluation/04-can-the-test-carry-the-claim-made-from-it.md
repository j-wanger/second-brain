---
id: evaluation/4
theme: evaluation
question: Can the test carry the claim made from it?
principle: Hold out data as general as the claim, and before scoring close the routes by which test answers, shortcuts or evaluation cues could raise the score.
check: 'Inspect the claim text and the pre-scoring audit record. PASS: the claim states its holdout scope, and the record dated before scoring shows each of six routes checked and closed or recorded as open: contamination, label leakage into memory or helpers, instruction-versus-hidden-test mismatch, open shortcuts, harness cues, and arm isolation verified from trajectories; any fixed benchmark in use has dated items and written refresh or retirement criteria; any run-success monitor is scored within task against a per-task base rate. PARTIAL: the scope is stated and some routes are checked, or benchmark retirement criteria or within-task monitor scoring is missing. GAP: the holdout scope is unstated or no audit precedes scoring.'
status: proposed
ideas:
- holdout-matches-the-claim
- benchmark-contamination
- plan-benchmark-retirement
- freeze-memory-before-scoring
- task-instruction-matches-hidden-tests
- close-easier-paths-to-the-goal
- verify-arm-isolation
- minimize-eval-to-production-gap
- score-under-meaning-preserving-changes
- judge-run-monitors-within-task
- test-defenses-against-adaptive-attackers
- simulated-attackers-pass-when-goal-fails
loose:
- pretraining-familiarity-need-not-help
from:
- evaluation/6
audit: passes
---
**Default:** Hold out data as general as the claim, and before scoring close the routes by which test answers, shortcuts or evaluation cues could raise the score. Check public-benchmark contamination, label leakage into memory or helper agents, task instructions that disagree with hidden tests, open shortcuts, harness cues and context leaking between arms, closing each or recording why it stays open. For a fixed benchmark, date its items and write refresh and retirement criteria when building it, since items leak into training data as it ages; refresh or retire it when they trigger. Re-run under meaning-preserving rewordings of tasks and tools, and score a run-success monitor within one task against its per-task base rate and a matched random choice, since pooled across tasks task difficulty alone raises its score.
**Why:** Without this, hardcoding the benchmark scored well, and one contaminated baseline run made a gap that shrank to non-significance when it was excluded. A fixed benchmark wears out: its top systems converge within its noise and its items leak into training data. Pooled across tasks, a run monitor's score mostly measured task difficulty.
**Changes when:** The claim is that a security defence works: the holdout is an attacker who knows the design and adapts, and an attacker persona's test passes only when its goal is not achieved, since near-zero success against a fixed attack set says little.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
