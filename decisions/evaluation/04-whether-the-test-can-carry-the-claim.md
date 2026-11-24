---
id: evaluation/4
theme: evaluation
question: Whether the test can carry the claim
status: proposed
ideas:
- benchmark-contamination
- close-easier-paths-to-the-goal
- freeze-memory-before-scoring
- holdout-matches-the-claim
- minimize-eval-to-production-gap
- plan-benchmark-retirement
- pretraining-familiarity-need-not-help
- score-under-meaning-preserving-changes
- simulated-attackers-pass-when-goal-fails
- success-decays-with-horizon
- task-instruction-matches-hidden-tests
- test-defenses-against-adaptive-attackers
- verify-arm-isolation
loose:
- pretraining-familiarity-need-not-help
---
**Default:** Hold out data as general as the claim: unseen samples for one distribution, unseen tasks for a domain, unseen domains for a general claim [[holdout-matches-the-claim]]. Probe a model's familiarity with a public benchmark's answers before trusting its score [[benchmark-contamination]], and write a benchmark's retirement criteria when you build it [[plan-benchmark-retirement]]. Memory the agent learns, and any helper that prepares its context or simulates the user, must not see test labels [[freeze-memory-before-scoring]]. Check each task's instruction against its hidden tests [[task-instruction-matches-hidden-tests]] and close easier routes to the goal [[close-easier-paths-to-the-goal]]. Before comparing arms, verify from the trajectories that each got only its intended context [[verify-arm-isolation]].
**Why:** Without this, hardcoding the benchmark scores well [[authored-corpus-perfect-score-real-pair]], and one contaminated baseline run made a gap that shrank to non-significance when it was excluded [[contaminated-run-made-the-gap]].
**Changes when:** the claim is that a security defence works. Then the holdout is an attacker who knows the design and adapts [[test-defenses-against-adaptive-attackers]].

## History
- 2026-11-23: extracted verbatim from themes/evaluation.md section 4; ideas placed by the principles dry run (review/principles/)
