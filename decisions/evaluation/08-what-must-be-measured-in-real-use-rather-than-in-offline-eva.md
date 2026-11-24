---
id: evaluation/8
theme: evaluation
question: What must be measured in real use rather than in offline evals?
principle: Measure what exists only in use, such as granted autonomy, oversight and time saved, from observed deployment and randomized timing, not offline evals or user self-report.
check: 'Applies only where the product states an autonomy, oversight or productivity figure; otherwise mark n/a. For each such figure, inspect its evidence. PASS: autonomy and oversight figures come from a sample of deployed sessions whose model-assigned labels were checked against human grades on a subset, and time-saved figures come from tasks randomly assigned to with-tool and without-tool conditions and timed. PARTIAL: deployed data is used but labels are unvalidated, or timing is not randomized. GAP: the figure rests on offline evals or user surveys.'
status: proposed
ideas:
- measure-oversight-in-deployment
- measure-tool-benefit-not-perceived
loose: []
from:
- evaluation/10
audit: passes
---
**Default:** Measure what exists only in use, such as granted autonomy, oversight and time saved, from observed deployment and randomized timing, not offline evals or user self-report. Sample deployed traffic, check model labels against human grades and use plain telemetry wherever code can count. Randomize tasks between with and without the tool and time them.
**Why:** Pre-deployment evals do not show how much autonomy people give agents or how they oversee them. Users' own sense of a tool's benefit can be wrong in sign and survive the experience.
**Changes when:** None known yet

## Open
- Conflict (review-surface/5 vs evaluation/8): A team claims its new review surface improves oversight. review-surface/5 counts the claim as met when reviewers are scored on a labelled set of known right and wrong items, which is an offline test. evaluation/8 says oversight figures must come from sampled deployed sessions with model labels checked against human grades, 'not offline evals'. The same claim is met under one decision and a gap under the other. State that review-surface/5 governs accuracy on known verdicts while evaluation/8 governs oversight as observed in deployment, or let one take precedence.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
