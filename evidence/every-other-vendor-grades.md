---
name: Every vendor but the agent's own grades it, with a second-vendor meta-judge
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Grade each answer with verifiers from every vendor except the agent's own; a judge and a different-vendor meta-judge grade it independently, the meta-judge never seeing the judge's grades, and a person adjudicates their disagreements.

## Sources
- sources/repos/williamcodes__who-verifies-the-tools.md: experiment/harness.py; unmeasured as a design

## History
- 2026-11-18 b163: created from the who-verifies-the-tools repo study; a grading design kept off the agent's own vendor
