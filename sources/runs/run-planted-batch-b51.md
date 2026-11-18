---
type: run
id: run-planted-batch-b51
preregistered: true
tests: [planted-ground-truth, label-independent-of-compared-systems, parallel-tasks-collide-in-shared-files]
feature: planted-tests
artifacts: [review/runs/planted-b51/, scripts/score_planted.py]
status: done
---
## Question
Does the ingest pipeline reach the outcomes an independent labeller expected for known sources, keep one finding single when two lanes read the same work, and add nothing new when a source it already holds is re-run?

## Design
Before round b51 to b54 ran, a model that runs no part of the pipeline (Sonnet) wrote 21 expected outcomes for 12 source notes in those batches (planted-b51-expectations.json, with confidence high, medium or low). Two notes on the same work (a repository and its paper) were split across b53 and b54, and one source already ingested in b15 was re-run in b51. Scored by scripts/score_planted.py against log.jsonl. The expectations were written before the round; the scoring rule was written after.

## Results
- Expected outcomes reached: 16 of 21 (high confidence 1 of 1, medium 11 of 14, low 4 of 6).
- Among reached attachments, polarity differed from the labeller's for 4.
- Split pair: each lane created the same two findings; the merge repair merged both pairs (2 merges), leaving no duplicate.
- Re-run of a held source: 0 new ideas; its 3 items already held were recognized and left unchanged.

## Limits
One labeller, one round, 12 notes. The scoring rule was written after the run. A miss can be the labeller's error: two of the five misses were defensible placements elsewhere.

## For each idea
- planted-ground-truth: supports: planted sources with known outcomes gave a reach rate without labelling every decision.
- label-independent-of-compared-systems: supports: expectations written by a model outside the pipeline, before the run, separated judging from doing.
- parallel-tasks-collide-in-shared-files: supports: two lanes reading the same work duplicated two findings, caught only at merge.
