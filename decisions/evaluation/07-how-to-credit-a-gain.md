---
id: evaluation/7
theme: evaluation
question: How to credit a gain
status: proposed
ideas:
- ablation-ladder
- attribute-by-run-boundary
- compare-like-windows
- fork-state-per-stage
- judge-part-changes-by-whole-run
- replay-diff-regression-noise-or-drift
---
**Default:** Score a ladder: baseline, then each ingredient added separately [[ablation-ladder]]. Snapshot and verify state after a stage and run each later stage on its own copy [[fork-state-per-stage]]; fork time grows with disk size [[forkable-disk-size-sets-fork-time]]. Assign each mechanism or failure to a layer by the run boundary: inside one run is the harness, across runs is the cross-run layer [[attribute-by-run-boundary]]. Count a live change as effective only across comparable before and after windows [[compare-like-windows]], and rule out noise and outside drift before calling a replay difference a regression [[replay-diff-regression-noise-or-drift]].
**Why:** Part of a named gain often comes from a better prompt or more compute; in one defence, removing only a prompt addendum returned evals to about base rates [[ablation-left-only-prompt-acting]].
**Changes when:** ingredients interact. Cuts made together broke a relay that one-at-a-time ablation missed [[joint-cuts-missed-by-single-ablation]]; no idea says when to test combinations.

## History
- 2026-11-23: extracted verbatim from themes/evaluation.md section 7; ideas placed by the principles dry run (review/principles/)
