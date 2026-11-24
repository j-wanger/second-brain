---
name: A start hook made the agent run a skill's start command it otherwise skipped
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
With a session-start hook, one harness ran a skill's start command in 16 of 16 trials against 1 of 16 without it; on a second harness, once its safety scanner allowed the command, 8 of 16 against 0 of 16.

## Sources
- sources/repos/garrytan__g-harness-evals.md: CHANGELOG; two tasks, all 8 starts on one; task success 16 of 16 in every arm, so no outcome effect; the skill cost 3 to 5 times as much per trial

## History
- 2026-11-23 b179: created from g-harness-evals note item 30 (measurement lens)
