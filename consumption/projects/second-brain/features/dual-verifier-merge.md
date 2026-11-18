---
type: feature
name: "Two verifier runs merged by code"
project: second-brain
status: built
implemented_in: ["scripts/batch.py", "scripts/workflows/lanes-ingest.js"]
governed_by:
  - {concept: rerun-one-checker-and-merge, status: met, how: "Every batch, fix and repair is judged by two independent verifier runs, and vmerge merges them per log line with no selector.", check: "./sb batch vmerge b165"}
  - {concept: approximate-toward-the-cheap-error, status: met, how: "A line is wrong if either run says wrong, unclear beats correct, and a hub is accepted only if both runs accept: the merge over-approximates failure.", check: "scripts/batch.py"}
  - {concept: grade-by-world-evidence, status: met, how: "Counts, the fixer trigger and the stop rule come from the verify files (vcount), never from the verifier's report.", check: "./sb batch vcount b165"}
  - {concept: union-of-checkers-catches-more, status: partial, how: "The two runs share one brief and model, so they are not checkers built differently; per-batch agreement (0.81 to 1.0 in r-b155) is recorded but never acted on.", check: "review/rounds.jsonl"}
---
Two verifier runs judge each item independently; code merges their files into one verdict per line (wrong if either says wrong), records their agreement, and counts verdicts from the merged file.

## Gaps
- union-of-checkers-catches-more: both runs use the same method; low agreement triggers nothing.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
