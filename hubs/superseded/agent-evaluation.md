---
type: problem
name: agent-evaluation
aliases: [benchmarking agents, measuring a context element]
---
How to measure whether an agent, or one part of its context, actually helps.

## Concepts
- separate-retrieval-from-use: Score finding separately from using
- planted-ground-truth: Plant known items to score exactly
- ablation-ladder: Add one ingredient at a time to see what each does
- freeze-memory-before-scoring: Keep evaluation data out of what the agent learns or sees
- distractor-probe: Add one irrelevant item and measure the damage
- measure-forward-transfer: Measure whether earlier tasks help later ones
- no-weighted-composite-score: Score per class, not one combined number
- shift-ground-truth-and-retest: Change the ground truth, then retest
- exposure-checkpoints: Ask the same task before, right after, and long after the evidence
- paired-noisy-variant: Make clean and noisy versions of the same input
- count-feedback-rounds: Count the feedback rounds an agent needs
- open-output-over-multiple-choice: Multiple choice hides failures that open answers show
- grade-by-world-evidence: Grade by evidence in the world, not the agent's words
- grader-surfaces-uncertainty: A grader says when it cannot judge
- diff-persistent-state: Diff persistent state before and after a run
- stale-use-probe: Plant superseded facts and score whether they are used
- probe-recognize-resist-act: Probe knowing, resisting and acting separately
- hidden-requirement-status: Score how each hidden requirement surfaced
- score-final-state: Score the final state, not the best turn
- audit-judge-against-humans: Check a model grader against independent labels
- small-gaps-need-intervals: Report run-to-run spread before ranking
- retention-over-lifespan: Check each fact stays stored for as long as it is needed
- score-decisions-as-made: Score an online decision on what it knew then
- oracle-arm: Give the ingredient perfectly to find the ceiling
- obligations-before-prohibitions: Doing nothing passes every prohibition
- entry-propagation-recovery: Inject at different steps to see where memory takes hold
- fork-state-per-stage: Run each later stage on its own copy of a verified state
- selective-repair: A memory repair must remove the bad and keep the good
- preregister-runs-keep-failures: Record every attempt before it runs, failures included
