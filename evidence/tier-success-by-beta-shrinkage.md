---
name: Predict each tier's success by shrinking sparse cohorts toward broader data
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Predict each model tier's success from past outcomes without a model call: a global (s+1)/(n+2) estimate, shrunk request-type and prompt-feature cohort estimates, forced monotonic across tiers; route to the first tier at or above 0.75.

## Sources
- sources/repos/BerriAI__litellm.md: complexity_router/tier_predictor.py; prior masses 200.0 and 20.0

## History
- 2026-11-17 b89: created from the litellm repo note
