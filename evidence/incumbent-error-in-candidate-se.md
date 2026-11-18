---
name: Include the incumbent's shared error in the candidate-versus-incumbent SE
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
When many candidate rollouts are compared with one incumbent per task, the incumbent's error is shared and does not average away: a naive per-rollout SD understates SE by about 20% at n=147. Use the larger of model-based and heterogeneity SE.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/racing.py; unmeasured beyond the docstring's figure

## History
- 2026-11-18 b156: created from the cap-evolve repo study
