---
name: A round cap held only in skill text stopped a fix loop in two stubbed runs
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence-}
---
In one orchestrator skill's scripted rehearsal with stubbed workers, a fix-round cap held only in skill text stopped the loop at round 3 and asked the owner in 2 of 2 runs, too few to show text holds a limit.

## Sources
- sources/repos/MarioMagdy__foreman.md: evals/rehearsals scenarios; the cap is held only in skill text, workers and reviewers stubbed, two repetitions, rule breaks self-reported, so it does not test whether text alone holds a limit

## History
- 2026-11-17 b99: created from the foreman repo study
- 2026-11-17 f-b99: verifier b99 (log 14334): a cap held only in skill text cannot support a limit held outside the agent; now a thin evidence- on limits-outside-the-agent, with its limits (text-held, stubbed, 2 runs) in the statement
