---
type: run
id: run-verifier-planted-b22
preregistered: false
tests: [independent-verifier, measure-checker-on-a-panel, planted-ground-truth]
feature: batch-verifier
artifacts: [review/runs/verifier-b22/, review/verifier-measurement.md]
status: done
---
## Question
How often does one batch verifier, as run on 2026-11-16, catch decisions known to be wrong, and how much do repeat runs on the same batch agree?

## Design
Batch b22 (16 sources, 133 judged log lines). A copy of the store had 10 errors planted in b22's decisions (plant.py; kinds support, use, kind, wording, layer, retrieval). One verifier run judged the planted copy (M). Three runs judged the unplanted store (A, the production run, and two repeats B and C). Hit: M marks the planted line wrong. Measured by measure.py. Not preregistered.

## Results
- Planted errors caught by M: 7 of 10 (rate 0.70, Clopper-Pearson 95% interval 0.348 to 0.933). Missed: one use, one kind, one wording error.
- Repeat agreement on the unplanted store: all three runs gave the same verdict on 99 of 133 lines (0.744). Pairwise kappa 0.317 (A-B), 0.745 (A-C), 0.289 (B-C).
- False alarms: of 123 unplanted lines judged by both A and M, M called wrong 2 lines that A judged correct.
- Failure kind matched the planted kind for 4 of the 7 catches.

## Limits
One planted run, 10 plants: the interval is wide. 3 of the 7 catches were lines A had already marked unclear, so part of the catch may be pre-existing doubt. A later check that merged a clean run with the planted run was not a valid two-verifier test (the runs judged different stores) and is not reported here; exp-verifier-one-vs-two replaces it.

## For each idea
- independent-verifier: supports: an independent checker caught most planted errors, measured against a key, as the idea asks.
- measure-checker-on-a-panel: supports: measuring the checker on planted errors exposed a 3-in-10 miss rate that self-reports would not show.
- planted-ground-truth: supports: planted errors gave a catch rate with no labelling of real outcomes.
