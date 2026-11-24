---
id: evaluation/10
theme: evaluation
question: What to measure in real use rather than in offline evals
status: proposed
ideas:
- measure-oversight-in-deployment
- measure-tool-benefit-not-perceived
---
**Default:** Measure how much autonomy people give agents and how they oversee them from sampled deployed traffic, with model labels checked against human grades and plain telemetry wherever code can count [[measure-oversight-in-deployment]]. Measure whether an AI tool speeds up its users by randomizing tasks between with and without it and timing them; do not ask the users [[measure-tool-benefit-not-perceived]].
**Why:** Pre-deployment evals do not show how much autonomy people give agents or how they oversee them [[measure-oversight-in-deployment]]; users' own sense of benefit can be wrong in sign and survive the experience [[measure-tool-benefit-not-perceived]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
