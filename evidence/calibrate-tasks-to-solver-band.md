---
name: Keep a generated task only if the current solver's reward sits inside a band with spread
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Run 4 rollouts of the current solver, up to 8 when the mean is within 0.15 of a band edge; keep the task when the mean lies inside the band and the reward standard deviation is at least 0.1.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/beta/autoenvscaling/README.md; rollouts that could not run are retried once, a rollout without a reward counts as 0 (unmeasured)

## History
- 2026-11-17 b95: created from the Reef repo study
