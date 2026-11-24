---
id: harness-engineering/4
theme: harness-engineering
question: How much compute, which model, what caps
status: proposed
ideas:
- agent-predicts-own-remaining-cost
- alternate-comparable-models-per-step
- coverage-then-selection
- helper-family-need-not-match
- learn-provider-limits-from-responses
- match-compute-to-difficulty
- size-the-step-cap
- small-model-for-narrow-helpers
- working-time-limit-needs-clock-limit
loose:
- learn-provider-limits-from-responses
---
**Default:** choose how to spend extra inference compute per task, by its difficulty for that model [[match-compute-to-difficulty]]; agents left alone keep one strategy whatever the task [[agents-keep-one-strategy]]. Measure coverage and selection apart [[coverage-then-selection]]. Move only mechanical decisions to cheaper models and keep judgment on the strongest tier [[cheapen-mechanics-not-judgment]] [[small-model-for-narrow-helpers]]. Set the step cap from the step counts successful runs need [[size-the-step-cap]], and put a clock limit beside any working-time limit [[working-time-limit-needs-clock-limit]]. While it works, the agent predicts bounds on its remaining cost and alerts when the task is unlikely to finish within budget [[agent-predicts-own-remaining-cost]]. Who holds the limits is agent boundaries' decision [[limits-outside-the-agent]].
**Why:** a cap below the need decides the result while looking like a capability failure [[low-turn-cap-collapsed-long-tasks]]; cheap reviewers missed planted defects [[cheap-tier-review-judgment-failed]].
**Changes when:** difficulty cannot be estimated for the task at hand, as on unseen benchmarks [[task-difficulty-predicted-coarsely]]: the store has no method for that case (see Tensions), and the agent's own estimate is not one [[agents-optimistic-about-own-budget]].

## History
- 2026-11-23: extracted verbatim from themes/harness-engineering.md section 4; ideas placed by the principles dry run (review/principles/)
