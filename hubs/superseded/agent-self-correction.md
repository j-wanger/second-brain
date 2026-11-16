---
type: problem
name: agent-self-correction
aliases: [learning from failure, trial-and-error without retraining, learning from past runs]
---
How an agent does better on its next attempt or next task by learning from its own past runs, without retraining the model.

## Concepts
- verbal-reflection-on-failure: Reflect in words after a failure
- self-correction-needs-external-signal: Self-correction needs an external signal
- induce-routines-from-successes: Distill reusable lessons from successful runs
- note-is-a-bet: A note is a bet on future usefulness
- drop-stale-before-exposure: Remove superseded facts before the agent sees them
- feedback-names-the-failure: Feedback names what failed, not just a score
- enforce-advice-at-action-points: Advice must be checked where it applies, not just held in context
- memory-on-retry: Use memory only after a memory-free attempt fails
