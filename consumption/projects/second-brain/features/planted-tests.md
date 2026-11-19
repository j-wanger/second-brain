---
type: feature
name: "Planted tests of the resolver and the verifier"
project: second-brain
status: built
implemented_in: ["review/planted-b4-b6.json", "review/planted-b4-b6.md", "review/verifier-measurement.md", "review/runs/", "scripts/score_planted.py", "scripts/exp_verifiers.py"]
governed_by:
  - {concept: planted-ground-truth, status: met, how: "Expected outcomes are written before a round by a labeller outside the pipeline: 13 b4-b6 sources (orchestrator-set, lenient, 13 of 13 reached), then 21 outcomes for 12 notes of rounds b51 to b54 on lanes and two-stage extraction, written by a model that runs no part of the pipeline (16 of 21 reached, run-planted-batch-b51), re-used to compare indexes (exp-index-size). One labeller, one round, scoring rule written after the run.", check: "./sb score_planted review/runs/planted-b51"}
  - {concept: plant-a-fault-to-run-the-recovery-path, status: met, how: "Known-wrong decisions are planted in store copies to run the verifier's catch path: 10 in b22 (run-verifier-planted-b22), 20 easy ones in b160 (exp-verifier-one-vs-two) and 20 subtle ones in b150 (exp-verifier-subtle), scored by a committed script with raw runs and keys in review/runs.", check: "scripts/exp_verifiers.py"}
  - {concept: measure-checker-on-a-panel, status: met, how: "The verifier is scored on plants it must reject and unplanted lines it must pass: 7 of 10 with 2 false alarms in 123 lines (b22), mean 0.975 of 20 with 1.25 false alarms per run (b160), mean 0.713 of 20 with 0 (b150). Three batches, one verifying model, 10 to 20 plants each.", check: "./sb exp_verifiers review/runs/exp-verifier-subtle"}
  - {concept: trivial-baseline-beside-skewed-scores, status: met, how: "Catch rates are reported beside the always-correct baseline (0 of 10 in b22) and the share of unplanted lines each run flags (0.243 in b160, 0.201 in b150), so a verifier that flags everything would show.", check: "./sb exp_verifiers review/runs/exp-verifier-one-vs-two"}
  - {concept: small-n-needs-exact-intervals, status: met, how: "Each catch rate carries an interval: Clopper-Pearson [0.35, 0.93] for 7 of 10, Wilson [0.839, 1.0] for 20 of 20 and [0.584, 0.919] for 16 of 20.", check: "./sb exp_verifiers review/runs/exp-verifier-subtle"}
  - {concept: holdout-matches-the-claim, status: partial, how: "The verifier tests use the production prompt on recent repo-study batches (b150, b160) and the b51 test covered lanes and two-stage extraction; no plant runs the whole current pipeline end to end (MAP.md and find, R3 hold, two merged verifier runs, merge repair, fix).", check: "none"}
---
Known answers hidden in real work: outcomes expected before a round by an outside labeller score the resolver (b4-b6, b51); wrong decisions planted in store copies score the verifier's catches and false alarms (b22, b160, b150).

## Gaps
- holdout-matches-the-claim: each planted test covers one stage on one batch; none runs the current pipeline end to end.

## Wanted demoted ideas
- judge-grader-on-anchor-not-downstream (technique on measure-checker-on-a-panel): it is the rule the verifier test follows, judging the grader on locked labelled items rather than on how much the store improves.

## History
- 2026-11-18 r1: created from the capability re-model (as built); planted-ground-truth moved here from preregistered-batches
- 2026-11-18 r3: updated from today's runs and process changes (planted-ground-truth, plant-a-fault-to-run-the-recovery-path and measure-checker-on-a-panel partial to met on run-planted-batch-b51, run-verifier-planted-b22, exp-verifier-one-vs-two and exp-verifier-subtle; holdout-matches-the-claim gap to partial; baselines and intervals updated)
