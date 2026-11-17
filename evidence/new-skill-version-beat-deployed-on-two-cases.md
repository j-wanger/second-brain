---
name: A new orchestrator skill version beat the deployed one on two cases
status: dropped
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Run against the deployed version on the same inputs, with criteria committed before the runs, a new orchestrator skill version was better in both of two cases: judge rank 1.5 vs 3.5, criteria 13/14 vs 8/14.

## Sources
- sources/repos/MarioMagdy__foreman.md: evals/STUDIES.md; two private projects, raw data gitignored, only the verdict recorded; shipped after 3 fixes a follow-up run confirmed

## History
- 2026-11-17 b99: created from the foreman repo study
- 2026-11-17 f-b99: dropped (verifier b99, log 14335): one agent running two skill versions does not test whether a change's value depends on the agent running it; a release verdict with no idea it supports
