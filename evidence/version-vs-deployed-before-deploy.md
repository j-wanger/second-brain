---
name: Run a new version against the deployed one before it deploys
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
  - {to: stage-harness-change-live, as: technique}
---
Before a new version of an agent skill deploys, run it against the deployed version on the same inputs, and keep each study's verdict in a log beside the code.

## Sources
- sources/repos/MarioMagdy__foreman.md: evals/STUDIES.md rule and its study table (unmeasured as a rule)

## History
- 2026-11-17 b99: created from the foreman repo study
- 2026-11-19 b168: attached to stage-harness-change-live as technique (promotion pass): the pre-deploy stage, new version against deployed on the same inputs
