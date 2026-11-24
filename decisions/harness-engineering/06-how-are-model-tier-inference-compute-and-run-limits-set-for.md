---
id: harness-engineering/6
theme: harness-engineering
question: How are model tier, inference compute and run limits set for each role?
principle: Set each role's model tier, extra inference compute, and each run's step, clock-time and latency limits from measurements on your own tasks, never from defaults or the agent's own estimate.
check: 'List each model role, every routing or effort rule, the step cap, the clock-time limit, any latency target and the change history of the caps. PASS: every role below the top tier and every routing or effort rule cites a measurement on your tasks, otherwise one strong model runs at fixed effort; the step cap is at or above the recorded 90th percentile of successful runs'' step counts; a wall-clock limit is configured; caps are enforced by code outside the agent and any agent self-estimate can only alert; every cap change records a named person''s approval; any fix racing a person has a recorded time-to-human-action with median latency under it. PARTIAL: a downgrade or router rests only on vendor guidance or anecdote, the step cap is a default with no recorded distribution, or a racing fix has no latency measure. GAP: the model sets its own effort, an untested router picks the tier, there is no wall-clock limit, the agent''s estimate can stop or extend the run, or an automated step
  changed a cap with no named person approving.'
status: proposed
ideas:
- small-model-for-narrow-helpers
- match-compute-to-difficulty
- coverage-then-selection
- alternate-comparable-models-per-step
- helper-family-need-not-match
- size-the-step-cap
- working-time-limit-needs-clock-limit
- agent-predicts-own-remaining-cost
- deliver-before-the-human-acts
- mix-models-only-of-comparable-quality
loose:
- learn-provider-limits-from-responses
- overlap-tool-work-with-generation
- send-pre-turn-questions-at-arrival
- warm-cache-only-when-it-pays
audit: open
---
**Default:** Set each role's model tier, extra inference compute, and each run's step, clock-time and latency limits from measurements on your own tasks, never from defaults or the agent's own estimate. Keep judgment roles on the strongest tier, move a narrow helper to a cheaper model only after a per-role test clears it, and without a difficulty estimate validated on held-out tasks run one strong model at fixed effort. Put the step cap above the step counts successful runs need and add a clock-time limit beside any working-time limit, enforced outside the agent under [decision: "Where do the agent's restraints, budget, stop switch and authority ceiling live?"]; the agent's own effort or cost estimate may only raise an alert. Measurements propose the step and clock caps, but a named person applies each change: an automated step may measure and propose, never set a cap ([decision: "What wins when the automated improvement loop and a safety control disagree?"]). Where an automated fix or answer races a person doing the work, measure how soon they act after the trigger and keep latency under it; if required checks or the judgment tier cannot fit, deliver a suggestion rather than cut them, per [decision: "Which controls should an agent action get, given what it costs to get it wrong?"].
**Why:** A model picking its own effort did no better than random, one stronger model beat a router on agentic coding, and cheap-tier reviewers missed planted defects while narrow helpers lost little on smaller models. A cap below what successful runs need decides the result while looking like a capability failure (a 50-turn cap collapsed reward on long coding tasks and raising it recovered most), and a fix arriving after the person has started the work has no value (one repair-agent study).
**Changes when:** A helper's output becomes the main model's working context (summarizer, compactor): a cheaper summarizer hurt most, so test the pairing end to end and pair by result, not model family. A difficulty estimate predicts per-task gains on unseen tasks: choose the compute method (parallel samples, verifier search, revision) per task, measuring sample coverage and selector accuracy separately. Two models of similar strength are available: switching between them per step can beat either alone (far-apart pairs land between them), so test it as an arm. The person would not do the task themselves: there is no race, so no latency limit applies. None known yet for the step and clock caps.

## Open
- Checker: The check does not test 'if required checks or the judgment tier cannot fit, deliver a suggestion rather than cut them'. PASS checks only that median latency is under time-to-human-action, so cutting

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
