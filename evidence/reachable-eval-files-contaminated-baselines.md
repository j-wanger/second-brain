---
name: Eval files reachable on disk contaminated the no-skill arm
kind: finding
attached_to:
  - {to: verify-arm-isolation, as: evidence+}
---
With the eval tree reachable from the baseline's workspace, a contamination gate flagged 10 of 15 baseline runs, grader filenames alone read as instructions; in another eval, baselines that read the skill off disk scored up to 1.00.

## Sources
- sources/repos/trailofbits__skills.md: plugins/code-improver/evals/README.md and plugins/goal-prompt/evals/README.md; one version-comparison run; the 1.00 is an upper bound, run count not stated

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to verify-arm-isolation (consolidation): member of the new idea verify-arm-isolation
