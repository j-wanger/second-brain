---
type: feature
name: "Planted tests of the resolver and the verifier"
project: second-brain
status: built
implemented_in: ["review/planted-b4-b6.json", "review/planted-b4-b6.md", "review/verifier-measurement.md"]
governed_by:
  - {concept: planted-ground-truth, status: partial, how: "13 b4-b6 sources had expected targets, written before the run and kept outside the repo; 13 of 13 reached them. Lenient, set by the orchestrator, and never re-run on two-stage or lanes.", check: "review/planted-b4-b6.md"}
  - {concept: plant-a-fault-to-run-the-recovery-path, status: partial, how: "10 known-wrong decisions were planted in a copy of one batch to run the verifier's catch path; once, with the scoring script left outside the repo.", check: "review/verifier-measurement.md"}
  - {concept: measure-checker-on-a-panel, status: partial, how: "The verifier was scored on plants it must reject (7 of 10 caught) and unplanted lines it must pass (2 false alarms in 123), on a single batch.", check: "review/verifier-measurement.md"}
  - {concept: trivial-baseline-beside-skewed-scores, status: met, how: "The catch rate is reported beside the always-correct baseline (0 of 10).", check: "review/verifier-measurement.md"}
  - {concept: small-n-needs-exact-intervals, status: met, how: "The 7 of 10 catch rate carries a Clopper-Pearson interval [0.35, 0.93].", check: "review/verifier-measurement.md"}
  - {concept: holdout-matches-the-claim, status: gap, how: "Neither test covers the current pipeline (extract, lanes, two verifier runs, merge repair), which is what the store's quality claim is about.", check: "none"}
---
Known answers hidden in real work: expected targets for 13 sources in b4-b6 scored the resolver, and 10 planted wrong decisions scored the verifier's catch rate, false alarms and repeat agreement.

## Gaps
- planted-ground-truth: expectations set by the orchestrator, not the owner; lenient; 13 sources; old pipeline.
- plant-a-fault-to-run-the-recovery-path: one run, script not kept in the repo.
- measure-checker-on-a-panel: one batch, ten plants.
- holdout-matches-the-claim: no plant tests the current pipeline.

## Wanted demoted ideas
- judge-grader-on-anchor-not-downstream (technique on measure-checker-on-a-panel): it is the rule the verifier test follows, judging the grader on locked labelled items rather than on how much the store improves.

## History
- 2026-11-18 r1: created from the capability re-model (as built); planted-ground-truth moved here from preregistered-batches
