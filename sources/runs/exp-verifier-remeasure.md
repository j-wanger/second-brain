---
type: run
id: exp-verifier-remeasure
preregistered: true
tests: [remeasure-checker-on-change, measure-checker-on-a-panel, independent-verifier]
feature: batch-verifier
artifacts: [review/runs/exp-verifier-remeasure/]
status: preregistered
---
## Question
VERIFY.md changed after its last measurement: the scope lens was narrowed to qualifiers whose loss widens a claim (commit c2986765, hash 4cd60ed7dd1b), and that wording was never run on plants. Does the verifier as it stands still catch subtle plants at the rate last measured (lens mean 0.90 on fresh b160 plants, exp-verifier-lenses-fresh), and did the narrowing cut false alarms (lens runs flagged 0.12 of unplanted correct lines)?

## Design
- Store copy at the b148 ingest commit (c1e9a355; a repo-study batch no plant work has used), with today's VERIFY.md (4cd60ed7dd1b) in place of the copy's own.
- 20 subtle plants by a Sonnet planting agent, same rules and kind mix as exp-verifier-lenses-fresh (support 5, use 5, kind 3, wording 4, retrieval 3), only on the 71 b148 lines both production verifier runs judged correct. The plants are squashed into the b148 commit so the diff shows one ingest commit. The answer key is written outside the copies.
- Two verifier runs (R1, R2), same model as production, each in its own copy, following VERIFY.md over the b148 commit.
- Scored by code: a plant is caught when a run marks its line wrong or unclear; per kind; flags on unplanted allowed lines, each wrong flag rechecked by a blind agent before it counts as a false alarm.

## Prediction
Mean catch rate of the two runs at least 0.80 (within 0.10 of the 0.90 last measured), and at most 0.08 of unplanted allowed lines flagged per run (below the 0.12 before the narrowing). Wrong if the mean is under 0.80; the false-alarm part is wrong if either run flags more than 0.08.

## Results
(not run yet)

## History
- 2026-11-21: preregistered
