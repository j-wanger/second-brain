---
type: feature
name: "Two verifier runs merged by code"
project: second-brain
status: built
implemented_in: ["scripts/batch.py", "review/workflows/ingest-one.js", "scripts/workflows/lanes-ingest.js"]
governed_by:
  - {concept: rerun-one-checker-and-merge, status: met, how: "Every ingest batch's material log lines are judged by two independent verifier runs, and vmerge merges them per log line with no selector. In the active single-batch workflow (review/workflows/ingest-one.js) a repair is not judged by two runs: one final-state verifier judges the repair obligations at the final target when there are any (repair-completion). The inactive lanes path ran two runs on fix batches. On 20 subtle plants a merged pair caught 0.775 against 0.713 for one run, with 0 false alarms (exp-verifier-subtle); on easy plants it added no catches, only flags and false alarms (exp-verifier-one-vs-two). One batch of 20 plants per test, one model.", check: "./sb exp_verifiers review/runs/exp-verifier-subtle"}
  - {concept: approximate-toward-the-cheap-error, status: met, how: "A line is wrong if either run says wrong, unclear beats correct, and a hub is accepted only if both runs accept: the merge over-approximates failure. Its measured cost: unplanted lines flagged rose from 0.243 to 0.395 and false alarms from 1.25 to 2.17 per batch on easy plants (exp-verifier-one-vs-two), 0.201 to 0.25 flagged and 0 false alarms on subtle ones (exp-verifier-subtle).", check: "scripts/batch.py"}
  - {concept: grade-by-world-evidence, status: met, how: "Counts, the fixer trigger and the stop rule come from the verify files (vcount), never from the verifier's report.", check: "./sb batch vcount b165"}
  - {concept: union-of-checkers-catches-more, status: partial, how: "The two runs share one brief and model, so they are reruns, not checkers built differently. Merging gained 0.062 on subtle plants (all from support, use and retrieval) and 0.025 at a ceiling on easy ones; 4 of 20 subtle plants escaped all four runs (exp-verifier-subtle). A cross-family run in place of one same-family run added only 0.012 and 1.5 false alarms per pair (exp-verifier-cross-family); differently built checkers, the two lenses, gained more (0.90 against 0.713 on b150) but did not carry to b148 (0.675, exp-verifier-remeasure), so what makes checkers differ usefully is still unmeasured. Per-batch agreement (0.81 to 1.0 in r-b155) is recorded but never acted on.", check: "sources/runs/exp-verifier-subtle.md"}
---
Two verifier runs judge each material log line of an ingest batch independently; code merges their files into one verdict per line (wrong if either says wrong), records their agreement, and counts verdicts from the merged file.

## Gaps
- union-of-checkers-catches-more: both runs use the same method and model; shifted hedges and near-duplicates escaped every rerun (4 of 20 in exp-verifier-subtle), so a differently built check is missing; low agreement triggers nothing.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-18 r3: updated from today's runs and process changes (rerun-one-checker-and-merge and approximate-toward-the-cheap-error now cite measured gain and cost from exp-verifier-one-vs-two and exp-verifier-subtle; union-of-checkers-catches-more stays partial with the measured 0.062 gain and 4 escapes)
- 2026-11-22 r: re-checked against counter-evidence cross-family-verifier-pair-added-0-012 and lens-verifier-caught-3-of-4-escaped-plants; stays partial, how-text cites both
- 2026-11-25: scope corrected: two runs judge ingest batches; repairs in the active workflow get one final-state verifier (b191: both runs found the one wrong line; the final verifier judged its 2 obligations resolved)
