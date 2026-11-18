---
name: Label an edit's effect confounded unless a run isolates it
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
In reflection, give each changed component a verdict of helped, hurt, no observed effect or confounded, and prefer confounded when several components changed at once with no run isolating one, or one rollout is all the evidence.

## Sources
- sources/repos/google-research__harness2.md: core/prompts.py: an invented attribution poisons the library for every later task; unmeasured

## History
- 2026-11-17 b129: created from the Harness2 repo study
