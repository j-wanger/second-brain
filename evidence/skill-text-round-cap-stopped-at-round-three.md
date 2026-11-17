---
name: A skill's round cap stopped the fix loop and asked the owner
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
In one orchestrator skill's scripted rehearsal, the version with an escalation rule stopped at fix round 3 and asked the owner with a measured recommendation in 2 of 2 runs.

## Sources
- sources/repos/MarioMagdy__foreman.md: evals/rehearsals scenarios; the cap is held only in skill text, workers and reviewers stubbed, two repetitions, rule breaks self-reported, so it does not test whether text alone holds a limit

## History
- 2026-11-17 b99: created from the foreman repo study
